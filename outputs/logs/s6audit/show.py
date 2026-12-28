import sys; sys.path.insert(0,'/home/claude')
import pyqkit as K
from collections import defaultdict,Counter
V='/home/claude/vault'
C=K.table(V,'j/CLASSIFY.csv'); R={r['code']:r for r in K.table(V,'j/REGISTRY.csv')}
CB={c['instance_id']:c for c in C}
I={r['instance_id']:r for r in K.table(V,'l1/INSTANCES.csv')}
S=defaultdict(list)
for s in K.table(V,'l1/STEP-AWARDS.csv'): S[s['instance_id']].append(s)
def lines(i):
    out=[]
    for s in S.get(i,[]):
        m=s['marks']
        t=s['step_text']
        out.append(f"({m}) {t[:170]}")
    return out
if __name__=='__main__':
    full='-f' in sys.argv
    for code in [a for a in sys.argv[1:] if a!='-f']:
        r=R[code]
        print('#####',code,r['name'],'|',r['q_type'],r['topic_id'],r['family'],r['status'],'first',r['first_instance'])
        print('  ASKS:',r['asks_you_to']); print('  SKEL:',r['skeleton']); print('  NOTE:',r['note'])
        ids=[c['instance_id'] for c in C if c['code']==code]
        sh=Counter()
        for i in ids:
            if I[i]['rel']!='origin': sh[I[i]['rel_to']]+=1
        for i in ids:
            x=I[i]
            if x['rel']!='origin': continue
            print('  -',i,'+%d'%sh[i],'|',x['stem'][:260].replace('\n',' '), ('| OPT '+x['options'][:160]) if x['options'] else '')
            for l in lines(i)[:12]: print('        ',l)
