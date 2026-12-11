"""Audit whether a model fitted only on settlement windows transfers to non-settlement."""
import argparse,json
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from analyze_tog_multi_player import read, grouped, metrics

def main():
    p=argparse.ArgumentParser()
    p.add_argument('experiment',type=Path);d=p.parse_args().experiment
    names={'baseline':('duration_s','base_mean','delta_mean','base_contrast','delta_contrast')}
    names['context']=names['baseline']+('background_diff',)
    names['visual']=names['baseline']+('roi_mad','lower_roi_mad','flow','net_flow','flow_points')
    names['combined']=names['visual']+('background_diff',)
    demo={r['id']:r for r in read(d,'candidates')}
    h={r['id']:r for r in read(d,'review_labels') if r['head_0p9'] is not None}
    feat={(r['id'],r['type']):r for r in read(d,'motion_features') if r['window']=='0.9'}
    outputs=[];folds=[]
    for (p,s),ii in sorted(grouped(h,lambda i:(demo[i]['player'],demo[i]['match_id'])).items()):
        sub=sorted(i for i in ii if h[i]['control_head_0p9'] is not None)
        tr=sorted(i for i in h if demo[i]['match_id']!=s and demo[i]['player']!=p)
        trainy=[h[i]['head_0p9'] for i in tr]
        if not sub or len(set(trainy))<2:continue
        probs={k:[] for k in ('event','control')}
        for mode,keys in names.items():
            def X(ind,cond):return np.array([[feat[i,cond][k] for k in keys] for i in ind])
            model=make_pipeline(StandardScaler(),LogisticRegression(solver='lbfgs',max_iter=1000))
            model.fit(X(tr,'event'),trainy)
            for cond in probs:probs[cond].append(model.predict_proba(X(sub,cond))[:,1])
        folds.append(dict(player=p,series=s,pairs=len(sub),train_events=len(tr),train_positive=sum(trainy)))
        for j,i in enumerate(sub):
            for cond in probs:
                label=h[i]['head_0p9'] if cond=='event' else h[i]['control_head_0p9']
                outputs.append(dict(id=i,player=p,series=s,kind=cond,y=label,**{k:float(v[j]) for k,v in zip(names,probs[cond],strict=True)}))
    pred=f'{d}/control_predictions.jsonl'
    with open(pred,'w') as f:
        for r in outputs:f.write(json.dumps(r,separators=(',',':'))+'\n')
    out=dict(folds=folds,summary={kind:metrics(z) for kind,z in grouped(outputs,lambda r:r['kind']).items()})
    (d/'control_transfer.json').write_text(json.dumps(out,indent=2)+'\n')
    for k,v in out['summary'].items():print(k,[(m,s.get('n'),s.get('pos'),s.get('auc'),s.get('ap')) for m,s in v.items() if m in names])
if __name__=='__main__':main()
