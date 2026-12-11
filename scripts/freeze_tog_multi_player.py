"""Reconstruct the prespecified EWC roster from the research Demo export."""
import argparse, json, hashlib
from pathlib import Path
from collections import defaultdict, Counter
import pyarrow.parquet as pq

videos={'2396610':'I30m-F7oYiY','2396614':'pmyN2w-XNTQ','2396612':'o42F_-02_y4','2396559':'TvNoPuR1Xy8','2396577':'TYcb5A0Mf9Y','2396591':'DsTDbCBsJ30'}
players=['donk','sh1ro','magixx','zont1x','tN1R','ZywOo','apEX','ropz','flameZ','mezii']
def main():
 p=argparse.ArgumentParser()
 p.add_argument("demo",type=Path);p.add_argument("name_lookup",type=Path);p.add_argument("out",type=Path)
 a=p.parse_args()
 byid=defaultdict(Counter)
 for r in pq.read_table(a.name_lookup,columns=['victim_name','victim_steamid','attacker_name','attacker_steamid']).to_pylist():
  for k in ['victim','attacker']:
   byid[r[k+'_steamid']][r[k+'_name']]+=1
 lookup={k:c.most_common(1)[0][0] for k,c in byid.items() if c.most_common(1)[0][0] in players}
 assert len(set(lookup.values()))==10
 def load(n):return pq.read_table(a.demo/('demo_'+n+'.parquet'),filters=[('match_id','in',list(videos))]).to_pylist()
 team=defaultdict(dict); deaths=defaultdict(list); kills=defaultdict(list); endings={}
 for r in load('events'):
  m=r['map_uid']; key=m,r['real_round']
  if r['type']=='end':endings[key]=r['demo_tick']
  if r['type']!='kill':continue
  for k in ['attacker','victim']:
   pid=lookup.get(r[k+'_id'])
   if pid and r[k+'_team']:
    v=int(r[k+'_team']);assert team[m].setdefault(pid,v)==v
  deaths[key,lookup.get(r['victim_id'])].append(r['demo_tick'])
  kills[key,lookup.get(r['attacker_id'])].append(r['demo_tick'])
 out=[]; check=Counter()
 for r in sorted(load('rounds'),key=lambda r:(r['match_id'],r['map_number'],r['real_round'])):
  m=r['map_uid']; n=r['real_round']; key=m,n
  assert endings[key]==r['end']
  if n>24:continue
  assert set(team[m])==set(players[:10 if r['match_id']=='2396610' else 5])
  for pid in players:
   if pid not in team[m]:continue
   side='ct' if team[m][pid]==r['ct_team'] else 't'
   own=team[m][pid]; won=int(own==r['winner_team'])
   d=deaths[key,pid]; k=kills[key,pid]
   alive=int(not any(t<=r['end'] for t in d))
   if pid=='donk':
    assert won==r['won'] and side==r['side']
    check['survival_diff']+=int(alive!=r['survived'])
   out.append(dict(id=f'{m}_{n:02}_{pid}',round_id=f'{m}_{n:02}',player=pid,team='Spirit' if pid in players[:5] else 'Vitality',match_id=r['match_id'],map_uid=m,opponent=r['opponent'] if pid in players[:5] else 'spirit',map_number=r['map_number'],real_round=n,half=r['half'],side=side,won=won,survived=alive,kills_by_end=sum(t<=r['end'] for t in k),death_tick=min(d,default=None),end_tick=r['end'],part=r['part'],reason=r['reason'],video_id=videos[r['match_id']],spirit_score=[r['score_for_before'],r['score_against_before']],spirit_won=r['won']))
 dest=a.out/'candidates.jsonl'; data=''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out).encode()
 if dest.exists() and dest.read_bytes()!=data:raise ValueError('Refusing to replace frozen list')
 dest.write_bytes(data)
 print(len(out),len(set(x['round_id'] for x in out)),check,hashlib.sha256(data).hexdigest())
 print(Counter((r['player'],r['won']) for r in out if r['survived']))
if __name__=='__main__':main()
