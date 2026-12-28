"""2022 pre-step of S6: a near-worded 2022 member never follows its group by script (her rule C1: decide by the solving chain).
Keeps exact repeats and G0038 (same planes, same point); every other 2022 member goes to its chapter's reader."""
import csv,collections,shutil
P='/home/claude/vault/work/S6-GROUPS.csv'; O='/home/user/maths-mining-instructions/outputs/logs/s6check/'
R=list(csv.DictReader(open(P,newline=''))); C=list(R[0]); shutil.copy(P,O+'S6-2022-GROUPS-RAW.csv')
g=collections.defaultdict(list)
for r in R: g[r['group_id']].append(r)
keep_near={'T2-2022C-6561-Q11':'same question as T2-2022-6511-Q08: same two planes, same point (2, 1, 3); only "vector equation" against "equation"'}
out=[];rul=[]
for k,v in g.items():
    kept=[]
    for x in v:
        y='2022' in x['instance_id'].split('-')[1]
        lead=[z['instance_id'] for z in v if z['leader']=='y'][0]
        if x['leader']!='y' and y:
            ex=x['how']=='exact' or x['instance_id'] in keep_near
            rul.append({'group_id':k,'instance_id':x['instance_id'],'leader':lead,'how':x['how'],'ruling':'follow' if ex else 'to the reader','reason':keep_near.get(x['instance_id'],'word-for-word repeat' if ex else 'only the wording is near; the solving chain decides, so the chapter reader sees it as a row of its own')})
            if not ex: continue
        kept.append(x)
    if len(kept)>1: out+=kept
with open(P,'w',newline='') as f: w=csv.DictWriter(f,C); w.writeheader(); w.writerows(out)
with open(O+'S6-2022-GROUPS-RULINGS.csv','w',newline='') as f: w=csv.DictWriter(f,list(rul[0])); w.writeheader(); w.writerows(rul)
print(len(R),'->',len(out)); [print(r) for r in rul]
