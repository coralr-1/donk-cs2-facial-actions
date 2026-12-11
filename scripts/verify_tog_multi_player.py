"""Integrity checks for the public tables. --with-frames checks the local archive."""
import argparse, hashlib,json
from pathlib import Path
from collections import Counter

def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def load(p,k):return [json.loads(s) for s in (p/(k+'.jsonl')).read_text().splitlines()]

def main():
    q=argparse.ArgumentParser()
    q.add_argument('experiment',type=Path);q.add_argument('--with-frames',action='store_true')
    args=q.parse_args();d=args.experiment
    for p,h in json.loads((d/'freeze.json').read_text())['sha256'].items():assert sha(d/p)==h,p
    a=load(d,'capture_audit'); a={r['key']:r for r in a}
    c={x['id']:x for x in load(d,'candidates')}; obs=load(d,'sequences')
    labels={x['id']:x for x in load(d,'review_labels')};frames=load(d,'source_frames')
    f={(x['key'],x['n']):x for x in frames}
    assert sorted(x['code'] for x in labels.values())==list(range(1,1+len(labels)))
    assert len(f)==len(frames)
    seen=set()
    for r in obs:
        i=r['id'];k=r['key'];n=r['main'];v=a[k];src=c[i]
        assert i not in seen;seen.add(i)
        assert v['status']=='continuous' and n==list(range(v['last_pre']-4,v['last_pre']+6))
        assert src['round_id']==v['round_id'] and src['video_id']==v['video_id']
        t=lambda x:f[k,x]['time_s']
        assert all(f[k,j]['video_id']==v['video_id'] for j in n)
        assert all(0<t(y)-t(x)<=.11 for x,y in zip(n,n[1:]))
        assert 0<t(n[5])-t(n[4])<=.5
        for ns,(j,control) in r['windows'].items():
            assert abs(float(ns)-(t(j)-t(n[4])))<=.05001
            if control:
                x,y=control; assert x<y<n[4]
                assert abs((t(y)-t(x))-(t(j)-t(n[4])))<=.03501
        if i in labels:
            z=labels[i];zz=z['frames'];assert len(zz)==10
            assert [(l['n'],l['phase']) for l in zz]==[(j,'pre' if i<5 else 'post') for i,j in enumerate(n)]
            assert z['head_0p9'] is None or '0.9' in r['windows']
            assert z['control_head_0p9'] is None or r['windows']['0.9'][1]
    matches=load(d,'matched')
    assert len({p[t] for p in matches for t in ('loss','win')})==2*len(matches)
    for p in matches:
        l,w=(c[p[t]] for t in ('loss','win'))
        assert l['won']==0 and w['won']==1 and l['survived']==w['survived']==1
        assert all(l[k]==w[k] for k in ('match_id','map_uid','half','side','player'))
        assert p['loss'] in labels and p['win'] in labels
    R=json.loads((d/'results.json').read_text());pred=load(d,'predictions')
    for mode,z in R['validation'].items():
        sub=[x for x in pred if x['mode']==mode]
        assert len({x['id'] for x in sub})==len(sub)
        assert len(sub)==z['metrics']['visual']['n']
        for fold in z['folds']:
            a_=[x for x in sub if x['player']==fold['player'] and x['series']==fold['series']]
            t_=[x for x in sub if x['player']!=fold['player'] and x['series']!=fold['series']]
            assert len(a_)==fold['test'] and len(t_)==fold['train'] and sum(x['y'] for x in t_)==fold['train_pos']
            assert all(x['y']==labels[x['id']]['head_0p9'] for x in a_)
    if args.with_frames:
        for (k,i),r in f.items():
            src=d/'private'/'source'/k
            assert sha(src/f'{i:04d}.jpg')==r['sha256'], (k,i)
            assert abs(r['time_s']-r['pts_num']/r['pts_den'])<1e-6
    print(json.dumps({'coverage':dict(Counter(r['status'] for r in a.values())),'sequences':len(obs),'labels':len(labels),
                      'matches':len(matches),'predictions':len(pred),'local_frames_checked':len(f) if args.with_frames else 0}))
if __name__=='__main__':main()
