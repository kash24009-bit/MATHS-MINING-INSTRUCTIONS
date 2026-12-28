"""TR-T2-2022C-65B6: every final answer recomputed; lines, totals, labels and the rows' notes compared. Standard library only."""
import sys, csv, math
from fractions import Fraction as F
from itertools import permutations, product
sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; P='T2-2022C-65B6'
I={r['instance_id']:r for r in K.table(V,'l1/INSTANCES.csv') if r['paper_id']==P}
C={r['instance_id']:r['code'] for r in K.table(V,'j/CLASSIFY.csv')}
SRC={s['award_id']:s for s in K.table(V,'l1/STEP-AWARDS.csv')}
R=list(csv.DictReader(open(V+f'/work/TR-{P}__STEP-AWARDS.csv')))
L={}
for r in R: L.setdefault(r['instance_id'][len(P)+1:],[]).append(r)
res=[]
def ok(q,name,cond): res.append((q,name,bool(cond)))
def d(f,x,h=1e-5): return (f(x+h)-f(x-h))/(2*h)
def near(a,b,e=1e-6): return abs(a-b)<e
def simpson(f,a,b,n=20000):
    h=(b-a)/n; return h/3*(f(a)+f(b)+4*sum(f(a+(2*i-1)*h) for i in range(1,n//2+1))+2*sum(f(a+2*i*h) for i in range(1,n//2)))
cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
dot=lambda a,b:sum(x*y for x,y in zip(a,b)); sub=lambda a,b:tuple(x-y for x,y in zip(a,b)); add=lambda a,b:tuple(x+y for x,y in zip(a,b))
def has(q,*frag):
    t=' || '.join(r['step_text'] for r in L[q]); return all(f in t for f in frag)
def note(q,*frag): return all(f in I[f'{P}-{q}']['note'] for f in frag)
log=math.log
# Q1
y=lambda x:math.tan(x+x**3/3+.1)
ok('Q01','dy/dx=(1+x^2)(1+y^2)',all(near(d(y,x),(1+x*x)*(1+y(x)**2),1e-5) for x in(-.5,.1,.6)) and has('Q01','tan^-1 y = x + x^3/3 + C') and note('Q01','tan^-1 y = x + x^3/3 + C'))
# Q2
ok('Q02A','derivative',all(near(d(lambda x:.25*math.asin(x**4),x),x**3/math.sqrt(1-x**8)) for x in(-.7,.3,.8)) and has('Q02A','(1/4) sin^-1 (x^4) + C') and note('Q02A','(1/4) sin^-1(x^4) + C'))
ok('Q02B','derivative',all(near(d(lambda x:math.exp(x)/(x+1),x),math.exp(x)*x/(x+1)**2) for x in(-3,.3,1.5)) and has('Q02B','= e^x/(x + 1) + C') and note('Q02B','e^x/(x + 1) + C'))
ok('Q02B','split integrand',all(near(1/(x+1)-1/(x+1)**2,x/(x+1)**2) for x in(-3,.3,1.5)))
# Q3
deck=[c for c in 'R'*26+'B'*26]; same=sum(1 for i,j in permutations(range(52),2) if deck[i]==deck[j])
ok('Q03','counted',F(same,52*51)==F(25,51)==2*F(26,52)*F(25,51) and has('Q03','25/51') and note('Q03','25/51'))
# Q4
b='WWRRBBB'; cnt=[0]*3
for p in product(b,repeat=2): cnt[p.count('W')]+=1
ok('Q04','counted',[F(c,49) for c in cnt]==[F(25,49),F(20,49),F(4,49)] and has('Q04','25/49','20/49','4/49') and note('Q04','25/49, 20/49, 4/49'))
# Q5
f=lambda l:dot(add((2,-1,l),(3,1,-2)),sub((2,-1,l),(3,1,-2)))
ok('Q05','roots',[l for l in range(-50,51) if f(l)==0]==[-3,3] and all(f(l)==5+l*l-14 for l in range(9)) and has('Q05','(5 + lambda^2) - 14 = 0','lambda = +3 or -3') and note('Q05','lambda = 3 or -3'))
# Q6
pt=lambda l:(1-l,2*l-1,2*l+3)
ok('Q06','line and DCs',pt(0)==(1,-1,3) and sub(pt(1),pt(0))==(-1,2,2) and dot((-1,2,2),(-1,2,2))==9 and has('Q06','-1/3, 2/3, 2/3') and note('Q06','-1/3, 2/3, 2/3'))
# Q7
ok('Q07','value',F(2)+F(18)==20 and near(simpson(lambda x:abs(x+2),-4,-2)+simpson(lambda x:abs(x+2),-2,4),20) and has('Q07','= 20') and note('Q07','2 + 18 = 20'))
# Q8A
v=lambda x:x*math.atan(1-log(x))
ok('Q08A','equation and condition',near(v(1),math.pi/4) and all(near(x*math.cos(v(x)/x)**2-v(x)+x*d(v,x),0,1e-6) for x in(.6,1,1.8,2.4)) and has('Q08A','tan (y/x) = 1 - log |x|') and note('Q08A','tan(y/x) = 1 - log|x|'))
# Q8B
w=lambda x,c=1.7:-x-1+c*math.exp(x)
ok('Q08B','equation',all(near((x+w(x))/d(w,x),1,1e-6) for x in(-1,.2,1.3)) and all(near(d(lambda t:-t*math.exp(-t)-math.exp(-t),x),x*math.exp(-x)) for x in(-1,.5,2)) and has('Q08B','x + y + 1 = C e^x') and note('Q08B','x + y + 1 = C e^x'))
# Q9
bc=cross((-2,3,2),(2,2,3)); ok('Q09-i','cross',bc==(5,10,-10) and has('Q09-i','5i^ + 10j^ - 10k^') and note('Q09-i','5i^ + 10j^ - 10k^'))
ok('Q09-ii','triple',dot((1,2,4),bc)==-15==5+20-40 and has('Q09-ii','= -15') and note('Q09-ii','-15'))
# Q10
A,B=(-1,3,2),(-4,2,-2); dr=tuple(-x for x in sub(B,A)); t=F(5-A[0],dr[0])
ok('Q10A','line, lambda',dr==(3,1,4) and t==2==F(5-A[1],dr[1]) and A[2]+t*dr[2]==10 and has('Q10A','lambda = 10','(x + 1)/3 = (y - 3)/1 = (z - 2)/4') and note('Q10A','lambda = 10','(x + 1)/3 = (y - 3)/1 = (z - 2)/4'))
a21=sub((2,-1,-1),(1,2,1)); n=cross((1,-1,1),(2,1,2))
ok('Q10B','SD',a21==(1,-3,-2) and n==(-3,0,3) and dot(a21,n)==-9 and dot(n,n)==18 and near(9/math.sqrt(18),3/math.sqrt(2),1e-12) and has('Q10B','3/sqrt(2)') and note('Q10B','3/sqrt(2)'))
# Q11
g=lambda x:-(2/7)*log(abs(x+2))-(3/14)*log(abs(3-2*x))
ok('Q11','derivative and constants',all(near(d(g,x),x/((x+2)*(3-2*x)),1e-6) for x in(-4,.4,3)) and all(F(-2,7)*(3-2*x)+F(3,7)*(x+2)==x for x in range(5)) and has('Q11','-(2/7) log |x + 2| - (3/14) log |3 - 2x| + C') and note('Q11','-(2/7) log|x + 2| - (3/14) log|3 - 2x| + C'))
# Q12
e=2*simpson(lambda x:.75*math.sqrt(16-x*x),0,2)
ok('Q12A','area',near(e,3*math.sqrt(3)+2*math.pi) and has('Q12A','3 sqrt(3) + 2pi') and note('Q12A','3 sqrt(3) + 2pi'))
ok('Q12B','area',near(2*simpson(lambda x:2*math.sqrt(x),1,4),56/3) and F(8,3)*7==F(56,3) and has('Q12B','56/3') and note('Q12B','56/3'))
# Q13
p,q,r=(4,3,4),(5,3,1),(7,6,2); m=cross(sub(q,p),sub(r,p))
ok('Q13','plane, distance',sub(q,p)==(1,0,-3) and sub(r,p)==(3,3,-2) and m==(9,-7,3) and all(dot(m,z)==27 for z in(p,q,r)) and dot(m,m)==139 and has('Q13','9x - 7y + 3z = 27','27/sqrt(139)') and note('Q13','9x - 7y + 3z = 27','27/sqrt(139)'))
# Q14
pa=F(60,100)*F(5,100)+F(40,100)*F(10,100)
ok('Q14-a','total probability',pa==F(7,100) and has('Q14-a','0.07') and note('Q14-a','0.07'))
ok('Q14-b','Bayes',F(40,100)*F(10,100)/pa==F(4,7) and has('Q14-b','4/7') and note('Q14-b','4/7'))
# totals, labels
tot={}; prov={}
for r in R:
    q=r['instance_id'][len(P)+1:]; i=I[r['instance_id']]; key='Q09' if q.startswith('Q09') else q
    tot[key]=tot.get(key,0)+float(r['marks']); prov.setdefault(i['q_no'],set()).add(r['provenance'].split(':')[0])
    ok(q,'page/file',r['source_page']==i['source_page'] and r['file_id']==i['file_id'])
    if r['provenance'].startswith('TRANSFERRED:'):
        s=SRC[r['provenance'][12:]]; ok(q,'source line '+s['award_id'],s['provenance']=='PRINTED' and s['marks']==r['marks'] and s['step_kind']==r['step_kind'] and s['step_no']==r['step_no'] and C[s['instance_id']]==C[r['instance_id']])
for k,x in tot.items():
    i=I[f'{P}-Q09-i'] if k=='Q09' else I[f'{P}-{k}']; ok(k,'total',x==float(i['marks_part'] or i['q_marks_printed'])); print(k,'total',x,'printed',i['marks_part'] or i['q_marks_printed'])
ok('all','one provenance per question',len(prov)==14 and all(len(x)==1 for x in prov.values()))
ok('all','20 rows',len(L)==20==len(I))
print({k:list(x)[0] for k,x in prov.items()})
bad=[x for x in res if not x[2]]; ans=[x for x in res if x[1] not in('page/file','total') and not x[1].startswith('source line') and x[0]!='all']
print(len(R),'lines;',len({x[0] for x in ans if x[2]}),'of 20 rows with answers confirmed;',len(res),'checks;','ALL PASS' if not bad else ('FAIL',bad))
