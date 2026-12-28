import sys,csv
sys.path.insert(0,'/home/claude/render/sr2022')
from show import *
W=V+'/work/'; U='S6-AUDIT-2022'
H=K.SCHEMA['j/REGISTRY.csv']
NT='No trap printed in the 2022-2026 schemes'
def new(code,fam,topic,qt,name,asks,skel,first,src):
    assert code not in R and len(name.split())<=12 and len(asks.split())<=30,(code,len(name.split()),len(asks.split()))
    assert I[first]['q_type']==qt and I[first]['topic_id']==topic,(first,I[first]['q_type'],I[first]['topic_id'])
    assert any(r['family']==fam for r in R.values()),fam
    return dict(code=code,family=fam,chapter=code.split('-')[1],topic_id=topic,q_type=qt,name=name,asks_you_to=asks,skeleton=skel,traps=NT,status='VERIFIED',alias_of='',issued_batch='B07',first_instance=first,note=f'issued at the 2022 audit from {first}; split from {src}')
MC='correct option from the key (1); no working is marked'
rows=[
new('MA-05-052','FAM-05-07 Logarithmic differentiation','T-05-07','NUM','Differentiate a sum of powers in both variables equal to a constant',
 'Asks you to differentiate an equation whose terms are powers in both x and y, each term by its own logarithm, and collect dy/dx.',
 'each power named and the sum of their derivatives set equal to zero (inside the last line, or 1); logarithm of each power taken and differentiated, with dy/dx kept inside where y is in the power (1 each); all terms put together and dy/dx collected (1)',
 '2025-6551-Q34B','MA-05-009'),
new('MA-07-034','FAM-07-05 Integration by parts','T-07-04','NUM','Integrate by parts until the integral returns, then solve for it',
 'Asks you to integrate a product by parts, once or twice, until the original integral appears again, then collect it on one side and solve for it.',
 'integrand written as a product where it is not one (1/2, when needed); integration by parts applied with the two parts chosen (1); by parts again, or an identity used, so that the original integral returns (1/2 to 1); the integral collected on one side and solved for (1/2, or inside the result); result with the constant of integration, or the value between the limits (1/2 to 1)',
 '2024-6543-Q28','MA-07-005'),
new('MA-11-056','FAM-11-01 Direction cosines','T-11-02','MCQ','Find a line from the angles it makes with the axes (MCQ)',
 'Asks you to choose, from four options, the equation of a line through a point from the angles it makes with the axes, whose cosines give its direction.',
 MC,'2023-6522-Q07','MA-11-017'),
new('MA-12-021','FAM-12-02 Graphical method','T-12-02','MCQ','Find the optimum from the constraints alone (MCQ)',
 'Asks you to choose, from four options, the maximum or minimum of the objective function when only the constraints are given, so the corner points must be found first.',
 MC,'2025C-65S1-Q13','MA-12-018'),
]
def move_first(code,first,gone,to):
    r=dict(R[code]); assert r['first_instance']==gone and CB[first]['code']==code and I[first]['rel']=='origin' and I[first]['q_type']==r['q_type'] and I[first]['topic_id']==r['topic_id'],(code,I[first]['q_type'],r['q_type'],I[first]['topic_id'],r['topic_id'])
    r['first_instance']=first; r['note']+=f'; first_instance {gone} went to {to} at the 2022 audit, now {first}'
    return r
rows.append(move_first('MA-07-002','2026-6531-Q26A','SQP2627-041-Q21A','MA-07-007'))
rows.append(move_first('MA-13-017','2025-6551-Q31A-i','2025-6541-Q36-i','MA-13-013'))
a=dict(R['MA-09-007']); a['status']='ALIAS'; a['alias_of']='MA-09-006'
a['note']+='; merged into MA-09-006 at B07 (S6-AUDIT-2022, rows re-coded by expand --any because the q_types differ): same chain, variables separated, both sides integrated, constant from the given value, with the same marks as T2-2022-6522-Q06; both rate equations are printed and no mark is paid for the situation'
rows.append(a)
with open(W+U+'__REGISTRY.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=H,lineterminator='\n'); w.writeheader(); w.writerows(rows)
D=[('MA-01-002','2025-6561-Q28A-d2:H 2026C-6571-Q23:H 2026C-6571-Q26A-d2:M'),
('MA-04-030','2024-6531-Q38A-iii:H 2024C-65S1-Q38-ii:H'),
('MA-05-040','2025-6521-Q29A:H'),('MA-05-052','2024-6542-Q26:H 2025-6551-Q34B:H'),('MA-05-027','2023-65B-Q06:M'),
('MA-06-002','2023-6531-Q37B-iii:H'),('MA-06-003','2026-6551-Q23:M 2025-6561-Q23:M 2025-6562-Q23:M'),('MA-06-005','2025-6561-Q37A-iii:H'),
('MA-07-007','2023-6521-Q28:H 2023-6531-Q28:H 2025-6542-Q34A:H SQP2627-041-Q21A:H T2-2022-6512-Q09A:M'),
('MA-07-002','2024-6541-Q25:M 2023-6531-Q29A:M'),('MA-07-029','2026C-6573-Q32:M'),
('MA-07-034','2024-6543-Q28:H 2023-6511-Q31A:H T2-2022-6551-Q10A:H'),
('MA-08-001','2023-6541-Q33:H T2-2022C-65B6-Q12B:M'),
('MA-09-006','2025-6541-Q38-i:H 2025-6571-Q37-ii:H'),
('MA-11-005','2023C-65BC-Q35A:H'),('MA-11-011','2025-6561-Q30A:H'),('MA-11-026','2023-6512-Q07:H'),('MA-11-056','2023-6522-Q07:H 2023-6523-Q18:H'),
('MA-12-003','2024-6521-Q37-ii:H 2024-6543-Q30-i:H'),('MA-12-021','2025C-65S1-Q13:H 2024-65B-Q11:H 2023-65B-Q17:H'),
('MA-13-013','2025-6541-Q36-i:M'),('MA-13-011','2025-6542-Q29A:M'),('MA-13-048','2025-6571-Q17:M')]
dec=[]
for code,s in D:
    for t in s.split():
        i,c=t.rsplit(':',1); o=CB[i]; assert I[i]['rel']=='origin'
        dec.append(dict(instance_id=i,code=code,cog_level=o['cog_level'],competency=o['competency'],difficulty=o['difficulty'],confidence=c))
# cross-check with the proposals and rulings
A='/home/user/maths-mining-instructions/outputs/logs/s6audit/'
S={(r['chapter'],r['n']):r['verdict'] for r in csv.DictReader(open(A+'SECOND-RULINGS.csv'))}
NEW={('05','2'):'MA-05-052',('07','7'):'MA-07-034',('11','4'):'MA-11-056',('12','3'):'MA-12-021'}
want={}
for p in csv.DictReader(open(A+'PROPOSALS-PATTERNS.csv')):
    k=(p['chapter'],p['n'])
    if S[k]!='accept' or k in {('05','4'),('13','4')}: continue
    for i in p['rows'].split(): want[i]=NEW.get(k,p['to_code'])
assert want=={d['instance_id']:d['code'] for d in dec},set(want.items())^{(d['instance_id'],d['code']) for d in dec}
with open(W+U+'__DECISIONS.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(dec[0]),lineterminator='\n'); w.writeheader(); w.writerows(dec)
print(len(rows),'registry rows',len(dec),'decisions')
