"""Recompute the linked 32-tick check and the independent archive score using Python 3."""
import csv
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
def table(file):
    with (root/file).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def alive(s,offset):
    return 5-sum(int(i)>=offset for i in s.split(',') if i)
def credit(a,b,y):
    if a==b:return 0.5
    return float((a>b)==bool(int(y)))
def main():
    seats=defaultdict(list)
    for r in table('frag_clock.csv'):
        if r['delta']=='0' and r['pass_frame']=='1':
            seats[r['key']].append(r)
    rows=table('frag_replay.csv')
    assert all(r['integrity']=='complete' for r in rows)
    hit={'camera':0,'health':0,'contrast':0}
    points={s:0 for s in [*hit,'replay']}
    n=0
    for r in rows:
        key=r['key']
        assert abs(float(r['game_end'])-float(r['game_minus32'])-.5)<.001
        if key not in seats:continue
        n+=1
        assert len(seats[key])==10
        gt=[alive(r[s+'_deaths'],32) for s in 'ab']
        assert gt==[int(r['a32']),int(r['b32'])]
        points['replay']+=credit(*gt,r['won_demo'])
        for k,field,cut in [('camera','spread_sum',30721),('health','health_visible',1),('contrast','e',25)]:
            v=[sum(int(x[field])>=cut for x in seats[key] if x['bank']==b) for b in ['1','0']]
            hit[k]+=int(v==gt)
            points[k]+=credit(*v,r['won_demo'])
    print('All verified rounds',len(rows),'Linked rounds',n)
    print('Both counts correct',hit,'Points',points)
    archive=table('archive_rounds.csv')
    for j in [0,1,32,64,192]:
        score=sum(credit(alive(r['ct_deaths'],j),alive(r['t_deaths'],j),r['winner']=='ct') for r in archive)
        print('Archive only',j,score,len(archive),round(score/len(archive),6))
if __name__=='__main__':main()
