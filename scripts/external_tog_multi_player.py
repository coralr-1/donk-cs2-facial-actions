"""Exploratory cross-event predictions on selective-observer clips, with no external fitting."""
import argparse,json
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from analyze_tog_multi_player import read

def main():
    p=argparse.ArgumentParser()
    p.add_argument('experiment',type=Path);d=p.parse_args().experiment
    e=read(d,'external_sequences')
    y={x['id']:x['head_0p9'] for x in read(d,'review_labels') if x['head_0p9'] is not None}
    c={x['id']:x for x in read(d,'candidates')};s={x['id']:x for x in read(d,'sequences')}
    f={x['id']:x for x in read(d,'motion_features') if x['window']=='0.9' and x['type']=='event'}
    base=('duration_s','base_mean','delta_mean','base_contrast','delta_contrast')
    partitions={'baseline':base,'context':base+('background_diff',),
                'visual':base+('roi_mad','lower_roi_mad','flow','net_flow','flow_points')}
    partitions['combined']=partitions['visual']+('background_diff',)
    results=[]
    for row in e:
        assert row['id'] not in c
        roster=row['player'];train=sorted(i for i in y if c[i]['player']!=roster and not s[i]['prior_donk'])
        tt=[y[i] for i in train];out={}
        for name,keys in partitions.items():
            f_train=np.array([[f[i][k] for k in keys] for i in train])
            f_test=np.array([[row['features_0p9'][k] for k in keys]])
            model=make_pipeline(StandardScaler(),LogisticRegression(solver='lbfgs',max_iter=1000))
            model.fit(f_train,tt)
            out[name]=float(model.predict_proba(f_test)[0,1])
        results.append(dict(id=row['id'],train_n=len(train),train_pos=sum(tt),test_y=row['head_0p9'],probabilities=out))
    (d/'external_predictions.jsonl').write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in results))
    print('Predictive feasibility only:',[(r['id'],r['test_y'],round(r['probabilities']['combined'],3)) for r in results])
if __name__=='__main__':main()
