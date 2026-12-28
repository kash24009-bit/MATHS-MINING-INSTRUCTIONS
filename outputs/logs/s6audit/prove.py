import csv,sys
sys.path.insert(0,'/home/claude/render/sr2022')
from show import *
from collections import defaultdict
W=V+'/work/S6-AUDIT-2022__'
A='/home/user/maths-mining-instructions/outputs/logs/s6audit/'
E=list(csv.DictReader(open(W+'ERRATA.csv',encoding='utf-8')))
assert len({e['errata_id'] for e in E})==len(E) and all(e['file']=='j/CLASSIFY.csv' for e in E)
ch=defaultdict(dict)
for e in E:
    assert e['field'] not in ch[e['row_id']],e
    ch[e['row_id']][e['field']]=(e['old'],e['new'])
    assert CB[e['row_id']][e['field']]==e['old'],e      # old value stands in CLASSIFY
S={(r['chapter'],r['n']):r for r in csv.DictReader(open(A+'SECOND-RULINGS.csv'))}
NEW={('05','2'):'MA-05-052',('07','7'):'MA-07-034',('11','4'):'MA-11-056',('12','3'):'MA-12-021'}
want={}; why={}
for p in csv.DictReader(open(A+'PROPOSALS-PATTERNS.csv')):
    k=(p['chapter'],p['n'])
    if S[k]['verdict']!='accept': continue
    to=NEW.get(k,p['to_code'])
    for i in p['rows'].split():
        want[i]=(p['from_code'],to); why[i]=f"{p['op']} {k[0]} n {k[1]}: {S[k]['reason']}"
        for x in I.values():
            if x['rel']=='shuffle' and x['rel_to']==i:
                want[x['instance_id']]=(p['from_code'],to); why[x['instance_id']]=f"shuffle of {i}; {p['op']} {k[0]} n {k[1]}: {S[k]['reason']}"
got={i:f['code'] for i,f in ch.items() if 'code' in f}
assert got==want,(set(got)^set(want),[ (i,got[i],want[i]) for i in set(got)&set(want) if got[i]!=want[i]])
extra=[i for i in ch if i not in want]; assert not extra,extra
G=list(csv.DictReader(open(V+'/work/S6-GROUPS.csv')))
inG=[g for g in G if g['instance_id'] in want]
for i,f in ch.items():        # family agrees with the new code; only code, family, confidence (and shuffles' inherited judged fields) change
    fam=f.get('family',(None,CB[i]['family']))[1]; assert fam==R[want[i][1]]['family'],(i,fam)
oth={(k) for f in ch.values() for k in f}-{'code','family','confidence'}
print('fields changed:',Counter(k for f in ch.values() for k in f),'other:',oth)
o=[i for i in want if I[i]['rel']=='origin']; s=[i for i in want if I[i]['rel']=='shuffle']
print('rows changed',len(want),'origin',len(o),'shuffle',len(s),'| ERRATA',len(E),E[0]['errata_id'],E[-1]['errata_id'],'| in a repeat group',len(inG))
# every origin and its shuffles agree after the change; codes used after
fin={i:(got[i][1] if i in got else c['code']) for i,c in CB.items()}
bad=[x['instance_id'] for x in I.values() if x['rel']=='shuffle' and x['instance_id'] in fin and x['rel_to'] in fin and fin[x['instance_id']]!=fin[x['rel_to']]]
print('shuffle against origin mismatches',bad)
use=Counter(c for i,c in fin.items() if I[i]['rel']=='origin')
for c in sorted({c for t in want.values() for c in t}): print(c,R[c]['status'],'origin rows',use[c],'first',R[c]['first_instance'],'on it' if fin.get(R[c]['first_instance'])==c else 'NOT ON IT')
nf=[c for c,r in R.items() if r['status']=='VERIFIED' and r['first_instance'] in fin and fin[r['first_instance']]!=c]; print('VERIFIED codes whose first_instance is elsewhere',nf)
un=[c for c,r in R.items() if r['status']=='VERIFIED' and not use[c]]; print('VERIFIED codes with no row',un)
with open('/home/claude/render/S6-AUDIT-2022-CHANGED.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['instance_id','code_before','code_after','why'])
    for i in sorted(want,key=lambda i:(I[i]['chapter'],I[i]['rel_to'] or i,I[i]['rel']!='origin',i)): w.writerow([i,*got[i],why[i]])
