import csv,sys,collections,random
sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; W=V+'/work/'
def rd(f): 
    with open(f,newline='') as h: r=csv.DictReader(h); return list(r),r.fieldnames
def wr(f,R,C):
    with open(f,'w',newline='') as h: w=csv.DictWriter(h,C,extrasaction='ignore'); w.writeheader(); w.writerows(R)
I=[r for r in K.table(V,'l1/INSTANCES.csv') if r['paper_id'].startswith(('T2-2022','T2-2022C'))]
by={r['instance_id']:r for r in I}
sk,C=rd(W+'YC-2022__SKELETON.csv'); s5,C5=rd(W+'YC-2022__SKELETON-S5.csv')
have={r['instance_id'] for r in sk}; rnd=random.Random(20221228)
IMG=['T2-2022-6511','T2-2022-6512','T2-2022-6513','T2-2022-6531','T2-2022-6532','T2-2022-6533','T2-2022-6551','T2-2022-6552','T2-2022-6553','T2-2022C-65B6']
def add(r,why): sk.append(dict({c:r.get(c,'') for c in C if c!='why'},why=why)); have.add(r['instance_id'])
for r in I:
    if r['paper_id'] in IMG and r['instance_id'] not in have: add(r,'image-only-extra (MAT-2022-PROMPT B)')
pool=[r for r in I if r['paper_id']=='T2-2022-65B5' and r['instance_id'] not in have]
for r in rnd.sample(pool,max(0,12-sum(x['instance_id'].startswith('T2-2022-65B5') for x in sk))): add(r,'vi-extra (MAT-2022-PROMPT B)')
sk.sort(key=lambda x:(x['file_id'],int(x['source_page']),x['instance_id']))
wr(W+'YC-2022__SKELETON.csv',sk,C)
# schemes: at least 4 parts a scheme, 8 on the scans
steps=collections.defaultdict(list)
for s in K.table(V,'l1/STEP-AWARDS.csv'):
    if s['instance_id'] in by: steps[s['instance_id']].append(s)
h5={r['instance_id'] for r in s5}
for pid in sorted({r['paper_id'] for r in I}):
    ids=[r for r in I if r['paper_id']==pid and steps.get(r['instance_id'])]
    n=sum(x['instance_id'].startswith(pid+'-') for x in s5); want=min(len(ids),8 if pid.startswith('T2-2022-655') else 4)
    pool=[r for r in ids if r['instance_id'] not in h5]
    for r in rnd.sample(pool,min(len(pool),max(0,want-n))):
        ss=steps[r['instance_id']]
        s5.append({'instance_id':r['instance_id'],'q_no':r['q_no'],'side':r['side'],'part':r['part'],'scheme_file_id':ss[0]['file_id'],
          'scheme_pages':' '.join(map(str,sorted({int(x['source_page']) for x in ss}))),'why':'extra (MAT-2022-PROMPT B)'})
s5.sort(key=lambda x:(x['scheme_file_id'],x['instance_id'])); wr(W+'YC-2022__SKELETON-S5.csv',s5,C5)
G={'q1':['T2-2022-6551','T2-2022-6552','T2-2022-6553'],'q2':['T2-2022-6511','T2-2022-6512','T2-2022-6513'],'q3':['T2-2022-6531','T2-2022-6532','T2-2022-6533'],
   'q4':['T2-2022C-65B6','T2-2022-65B5','T2-2022C-6561','T2-2022C-6562','T2-2022C-6563'],'q5':['T2-2022-6521','T2-2022-6522','T2-2022-6523','T2-2022-6541','T2-2022-6542','T2-2022-6543']}
F={r['file_id']:r for r in K.table(V,'l1/FILES.csv')}
O='/home/claude/render/YC-2022/'
for g,ps in G.items():
    R=[x for x in sk if x['instance_id'].rsplit('-Q',1)[0] in ps]; R.sort(key=lambda x:(ps.index(x['instance_id'].rsplit('-Q',1)[0]),x['instance_id']))
    wr(O+f'SKELETON-{g}.csv',[{c:x[c] for c in C} for x in R],C)
    print(g,len(R),sorted({(x['instance_id'].rsplit('-Q',1)[0],x['file_id'],F[x['file_id']]['original_name'] if 'original_name' in F[x['file_id']] else '') for x in R}))
half=len(s5)//2
fs=sorted({x['scheme_file_id'] for x in s5}); 
cut=[];n=0
for f in fs:
    if n<half: cut.append(f); n+=sum(x['scheme_file_id']==f for x in s5)
wr(O+'SKELETON-s1.csv',[x for x in s5 if x['scheme_file_id'] in cut],C5); wr(O+'SKELETON-s2.csv',[x for x in s5 if x['scheme_file_id'] not in cut],C5)
print(len(sk),len(s5),n,collections.Counter(x['instance_id'].rsplit('-Q',1)[0] for x in s5))
print(F[fs[0]])
