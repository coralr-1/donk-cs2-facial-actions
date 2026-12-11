"""Reproduce the cohort, matched, delay, and validation statistics from public tables."""
import argparse, itertools, json
from pathlib import Path
from collections import Counter, defaultdict
import sklearn
import numpy as np
from scipy.stats import beta, binomtest
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def read(d,k):
    return [json.loads(s) for s in (d/(k+'.jsonl')).read_text().splitlines()]

def interval(k,n,alpha=.05):
    if not n:return None
    return [0. if k==0 else float(beta.ppf(alpha/2,k,n-k+1)),
            1. if k==n else float(beta.ppf(1-alpha/2,k+1,n-k))]

def proportion(v):
    v=[x for x in v if x is not None];n=len(v);k=sum(v)
    return dict(n=n,k=k,risk=k/n if n else None,cp=interval(k,n))

def grouped(x,key):
    result=defaultdict(list)
    for r in x:result[key(r)].append(r)
    return result

def pair_test(pairs):
    a=proportion([s[0] for s in pairs]); b=proportion([s[1] for s in pairs])
    if not pairs:return dict(a=a,b=b,rd=None,rd_ci=None)
    good=sum(x==1 and y==0 for x,y,*_ in pairs);bad=sum(x==0 and y==1 for x,y,*_ in pairs)
    l,u=interval(good,len(pairs),.025);m,v=interval(bad,len(pairs),.025)
    return dict(a=a,b=b,a_only=good,b_only=bad,rd=a['risk']-b['risk'],
                rd_ci=[l-v,u-m],discordants_p_independent=float(binomtest(good,good+bad).pvalue) if good+bad else 1)

def cluster(rows, rnd=12313):
    # Average within observed round, then series; all series have equal weight.
    group=grouped(rows,lambda r:r[0])
    effects={}
    for s,ll in sorted(group.items()):
        g=grouped(ll,lambda r:r[1])
        effects[s]=float(np.mean([np.mean([r[2] for r in q]) for q in g.values()]))
    v=np.array(list(effects.values()))
    if not len(v):return None
    coeffs=np.array(list(itertools.product([-1,1],repeat=len(v))))
    flip_p=float(np.mean(np.abs(coeffs@v)>=abs(v.sum())-1e-12))
    rr=np.random.default_rng(rnd)
    boot=rr.choice(v,(5000,len(v)),replace=True).mean(axis=1)
    return dict(n=len(rows),rounds=len({r[1] for r in rows}),k=len(v),series_effect=effects,mean=float(v.mean()),
                bootstrap95=np.percentile(boot,[2.5,97.5]).tolist() if np.ptp(v)>0 else None,signflip_p=flip_p)

def scalar_metrics(a,k):
    if not a:return dict(n=0)
    y=[r['y'] for r in a];p=[r[k] for r in a]
    v=dict(n=len(a),pos=sum(y),mean_p=float(np.mean(p)),brier=float(brier_score_loss(y,p)))
    if 0<sum(y)<len(a):v.update(auc=float(roc_auc_score(y,p)),ap=float(average_precision_score(y,p)))
    else:v.update(auc=None,ap=None)
    return v

def metrics(outputs):
    keys=['baseline','context','visual','combined'];y=np.array([r['y'] for r in outputs])
    info={k:scalar_metrics(outputs,k) for k in keys}
    rng=np.random.default_rng(20261211)
    series=grouped(range(len(outputs)),lambda i:outputs[i]['series'])
    if len(series)<3:return info
    ix=list(series.values())
    probs={k:np.array([r[k] for r in outputs]) for k in keys}
    boot={k:[] for k in keys}
    for _ in range(1200):
        sample=np.array(list(itertools.chain.from_iterable(ix[i] for i in rng.integers(len(ix),size=len(ix)))))
        yt=y[sample]
        if len(set(yt))<2:continue
        for k in keys:
            p=probs[k][sample]
            boot[k].append((roc_auc_score(yt,p),average_precision_score(yt,p)))
    for k in keys:
        if boot[k]:
            info[k]['auc_ap_cluster_percentiles']=np.percentile(np.array(boot[k]),[2.5,97.5],axis=0).T.tolist()
    for model in ('visual','combined'):
        info[model+'_minus_context']={
            'auc_ap_point':[info[model][k]-info['context'][k] for k in ('auc','ap')],
            'auc_ap_cluster_percentiles':np.percentile(np.array(boot[model])-np.array(boot['context']),[2.5,97.5],axis=0).T.tolist()
        }
    return info

def inference(c, s, la, F, allow):
    subset=sorted(i for i in la if la[i]['head_0p9'] is not None and allow(i))
    b=('duration_s','base_mean','delta_mean','base_contrast','delta_contrast')
    x=b+('background_diff',)
    v=b+('roi_mad','lower_roi_mad','flow','net_flow','flow_points')
    def key(i):return c[i]['player'],c[i]['match_id']
    outcomes=np.array([la[i]['head_0p9'] for i in subset])
    features={name:np.array([[F[i,'0.9','event'][j] for j in sel] for i in subset])
              for name,sel in [('baseline',b),('context',x),('visual',v),('combined',v+('background_diff',))]}
    folds=grouped(range(len(subset)),lambda j:key(subset[j]))
    outputs=[];audits=[]
    for (p,m),testing in sorted(folds.items()):
        train=[j for j,i in enumerate(subset) if c[i]['player']!=p and c[i]['match_id']!=m]
        n=len(train); pos=int(outcomes[train].sum())
        audits.append(dict(player=p,series=m,test=len(testing),train=n,train_pos=pos))
        if not 0<pos<n:continue
        pred={}
        for name,f in features.items():
            reg=make_pipeline(StandardScaler(),LogisticRegression(solver='lbfgs',max_iter=1000))
            reg.fit(f[train],outcomes[train])
            pred[name]=reg.predict_proba(f[testing])[:,1]
        for j,t in enumerate(testing):
            outputs.append(dict(id=subset[t],player=p,series=m,y=int(outcomes[t]),
                                **{name:float(l[j]) for name,l in pred.items()}))
    return outputs,audits

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('experiment',type=Path);args=parser.parse_args();d=args.experiment
    c={r['id']:r for r in read(d,'candidates')};s={r['id']:r for r in read(d,'sequences')}
    a=read(d,'capture_audit');src=read(d,'source_frames')
    la={r['id']:r for r in read(d,'review_labels')};pm=read(d,'matched')
    F={(r['id'],r['window'],r['type']):r for r in read(d,'motion_features')}
    prior={r['round_id'] for r in a if r['old_donk']}
    keys=('nearest','0.4','0.9','1.5','2.0','3.0')
    hkeys=('head_nearest','mouth_nearest','head_0p9','control_head_0p9')
    out=dict(versions=dict(sklearn=sklearn.__version__,numpy=np.__version__),
        counts=dict(audit=Counter(r['status'] for r in a),players=len({c[i]['player'] for i in s}),series=len({r['match_id'] for r in c.values()}),
                    source_frames=len(src),player_sequences=len(s),primary_crop_observations=10*len(s),
                    reviewed=len(la),reviewed_rounds=len({c[i]['round_id'] for i in la}),reviewed_donk=sum(c[i]['player']=='donk' for i in la),
                    uniq_reviewed_crops=10*len(la),n_prior=sum(x['prior_donk'] for x in s.values()),features=len(F)),
        labels={k:proportion([r[k] for r in la.values()]) for k in hkeys})
    close,wide=zip(*[(r['head_nearest'],r['head_0p9']) for r in la.values() if r['head_nearest'] is not None and r['head_0p9'] is not None])
    out['same_readable_nearest_0p9']=[proportion(close),proportion(wide)]
    gt={}
    for p,ii in grouped(la,lambda i:c[i]['player']).items():
        gt[p]={'roster':sum(c[i]['player']==p for i in s),'reviewed':len(ii),**{k:proportion([la[i][k] for i in ii]) for k in hkeys}}
    out['player_labels']=gt
    pairdetails=[];out['matches']={}
    for p in pm:
        l,w=p['loss'],p['win'];loss,win=c[l],c[w]
        assert not loss['won'] and win['won'] and all(i['survived'] for i in [loss,win])
        assert all(loss[k]==win[k] for k in ('player','side','match_id','map_uid','half'))
        la_l,la_w=la[l],la[w]
        pairdetails.append(dict(**p,player=loss['player'],series=loss['match_id'],strict=all(i['visible_head_ten'] and i['visible_mouth_ten'] for i in (la_l,la_w)),
                                prior=any(i['round_id'] in prior for i in (loss,win)),
                                postdeath=any(i['death_tick'] is not None and i['death_tick']>i['end_tick'] for i in (loss,win)),
                                head_nearest=[la_l['head_nearest'],la_w['head_nearest']],
                                head_0p9=[la_l['head_0p9'],la_w['head_0p9']],mouth_nearest=[la_l['mouth_nearest'],la_w['mouth_nearest']]))
    with (d/'pair_results.jsonl').open('w') as f:
        for r in pairdetails:f.write(json.dumps(r,separators=(',',':'))+'\n')
    for f,select in [('all',lambda p:True),('donk',lambda p:p['player']=='donk'),('strict',lambda p:p['strict']),
                     ('no_prior_or_postdeath',lambda p:not p['prior'] and not p['postdeath'])]:
        sub=[p for p in pairdetails if select(p)]
        result=dict(pairs=len(sub),players=len({p['player'] for p in sub}),series=len({p['series'] for p in sub}),
                    rounds=len({c[p[t]]['round_id'] for p in sub for t in ('loss','win')}))
        for k in ('head_nearest','head_0p9','mouth_nearest'):
            test=[(p[k][0],p[k][1],p) for p in sub if None not in p[k]]
            result[k]=pair_test(test)
            result[k]['by_series']=cluster([(p['series'],c[p['loss']]['round_id'],a-b) for a,b,p in test])
        out['matches'][f]=result
    delay={}
    for group, fn in [('all',lambda i:True),('donk',lambda i:c[i]['player']=='donk'),
                       ('not_prior',lambda i:c[i]['round_id'] not in prior),
                       ('common_windows',lambda i:all((i,k,'control') in F for k in keys[1:]))]:
        delay[group]={}
        have=[i for i in sorted(la) if fn(i) and la[i]['head_0p9'] is not None and la[i]['control_head_0p9'] is not None]
        pairs=[(la[i]['head_0p9'],la[i]['control_head_0p9']) for i in have]
        vh=pair_test(pairs)
        vh['by_series']=cluster([(c[i]['match_id'],c[i]['round_id'],l-r) for i,(l,r) in zip(have,pairs,strict=True)])
        delay[group]['review_0p9']=vh
        for k in keys[1:]:
            have=[i for i in s if (i,k,'control') in F and fn(i)]
            z={'event_n':sum((i,k,'event') in F and fn(i) for i in s),'matched_n':len(have)}
            for q in ('roi_mad','flow','lower_roi_mad','background_diff'):
                ds=[(c[i]['match_id'],c[i]['round_id'],F[i,k,'event'][q]-F[i,k,'control'][q]) for i in have]
                z[q]=cluster(ds)
            delay[group][k]=z
    out['delay']=delay
    pred=[];validation={}
    for mode,fn in [('full',lambda i:True),('base_no_prior',lambda i:s[i]['base_review'] and c[i]['round_id'] not in prior)]:
        pr,audit=inference(c,s,la,F,fn)
        pred+= [dict(mode=mode,**j) for j in pr]
        validation[mode]=dict(folds=audit,metrics=metrics(pr),donk=metrics([r for r in pr if r['player']=='donk']),
                              other=metrics([r for r in pr if r['player']!='donk']),
                              by_player={p:{name:scalar_metrics(v,name) for name in ('baseline','context','visual','combined')}
                                         for p,v in sorted(grouped(pr,lambda r:r['player']).items())})
    out['validation']=validation
    out['timing']=dict(nearest_gap=dict(zip(('min','median','max'),np.percentile([r['duration_s'] for r in F.values() if r['window']=='nearest'],[0,50,100]).tolist())))
    with (d/'predictions.jsonl').open('w') as f:
        for r in pred:f.write(json.dumps(r,separators=(',',':'))+'\n')
    (d/'results.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(out['counts'],out['labels'])
    print('matches',[(key,x['pairs'],x['head_nearest']['a']['n'],x['head_0p9']['a']) for key,x in out['matches'].items()])
    print('delay',delay['all']['review_0p9'])
    print('validation',[(k,v['metrics']['visual']['auc']) for k,v in validation.items()])
if __name__=='__main__':
    main()
