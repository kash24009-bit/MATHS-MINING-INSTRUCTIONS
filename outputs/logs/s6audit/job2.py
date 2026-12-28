import csv,subprocess
A='/home/user/maths-mining-instructions/outputs/logs/s6audit/'
T='/home/user/maths-mining-instructions/outputs/tools/mat_audit.py'
P=list(csv.DictReader(open(A+'PROPOSALS-PATTERNS.csv')))
S={(r['chapter'],r['n']):r for r in csv.DictReader(open(A+'SECOND-RULINGS.csv'))}
AG='; second reader agreed'
# short refusal reasons for the RULINGS lines
RF={('03','1'):"the two marked lines, 30(3000) + 20(4000) (1) and its value (1), are 007's own step of numbers of each kind times rates; the counts come from an earlier-class step with no mark",
('03','2'):"the double angle identities are Class 11 formulas, no new idea by themselves; the square matched entry by entry is 025's (same ruling as 04 n 3)",
('04','2'):"the equations (1 + 1; 1) are what every row of 029 forms before it writes AX = B; the two rows only stop one step earlier",
('04','3'):"the compound angle formula is a Class 11 formula, no new idea by itself, and no line marks it; the expansion is 014's (same ruling as 03 n 2)",
('07','6'):"the sign of a modulus between the limits is the reasoning of 2025-6511-Q03, 2024-6542-Q08 and 2026-6531-Q11 on 020, and no row of 019 holds a modulus; not plainly 019's",
('10','1'):"080's first marked line is the projection formula (1/2 to 1), which 040's lines never print, and 040 marks the sum (1) and its unit vector (1/2), which no row of 080 marks; a student of 040 alone cannot begin 080",
('11','5'):"015's relation, squares adding to one, settles the options with two Class 11 formulas, no new idea by themselves; one question only",
('12','2'):"the line through two points (1 1/2) is a Class 11 step, no new idea by itself; the signs of the constraints and the axes are 005's",
('13','1'):"006's lines hold for the six rows, its mean only where asked; their probabilities come from counted pairs or draws without replacement, not from 031's products over independent trials"}
KEEP={}  # new CODEPAIRS reasons
def rd(p):
    f=open(p,newline='',encoding='utf-8'); r=csv.DictReader(f); rows=list(r); return r.fieldnames,rows
def wr(p,h,rows):
    with open(p,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=h,lineterminator='\n'); w.writeheader(); w.writerows(rows)
touched=sorted({p['chapter'] for p in P}); log=[]
for cc in touched:
    h,rows=rd(A+f'CH{cc}__RULINGS.csv')
    for p in [p for p in P if p['chapter']==cc]:
        k=(cc,p['n']); ids=set(p['rows'].split()); v=S[k]['verdict']; hit=0
        for r in rows:
            if r['kind']=='close-wording' or r['ruling'] not in('move','merge','split'): continue
            rr=set(r['rows'].split()); cs=set(r['codes'].split())
            if r['kind'] in('member','raised'):
                ok=bool(ids&rr) and p['from_code'] in cs and (p['op']=='split' or p['to_code'] in cs)
            else: ok=p['from_code'] in cs or p['to_code'] in cs   # used-once, look-alike of a merge
            if not ok: continue
            hit+=1
            if v=='accept':
                if AG not in r['reason']: r['reason']=r['reason'].rstrip('.')+AG
            else:
                r['ruling']='keep'; r['reason']=r['reason'].rstrip('.')+'; second reader refused: '+RF[k]
            log.append((cc,p['n'],v,r['kind'],r['codes'],r['ruling']))
        assert hit or (cc,p['n']) in {('09','1'),('13','4')},(k,'no line')   # ruled on the pair of codes only
    wr(A+f'CH{cc}__RULINGS.csv',h,rows)
for l in log: print(*l)
# pairs of codes
def pair(cc,a,b,ruling,reason=None,add=None):
    p=A+f'CODEPAIRS-CH{cc}.csv'; h,rows=rd(p); n=0
    for r in rows:
        if {r['code_a'],r['code_b']}=={a,b}:
            n+=1; r['ruling']=ruling
            if reason: r['reason']=reason
            if add and add not in r['reason']: r['reason']=r['reason'].rstrip('.')+add
    assert n==1,(cc,a,b,n); wr(p,h,rows)
M='MA-'
pair('05',M+'05-002',M+'05-042','merge',add=AG)
pair('05',M+'05-011',M+'05-040','different',add=AG)
pair('05',M+'05-027',M+'05-029','different',add=AG)
pair('07',M+'07-002',M+'07-004','different',"Two methods: 002 substitutes and ends on a power, a sine or 1/t; 004 splits into partial fractions, finds the constants and ends on logarithms. Moved: 2024-6541-Q25 from 004 to 002, x^3(1 - 1/x^2), t = 1 - 1/x^2, (1/2) int dt/t, no partial fractions, as T2-2022-6523-Q06B on 002"+AG)
pair('07',M+'07-002',M+'07-007','different',"Two methods: 002 substitutes and ends on a power, a sine or 1/t; 007 ends on a special integral of a quadratic or its root, with or without a square to complete. Moved: 2023-6521-Q28, 2023-6531-Q28, 2025-6542-Q34A, SQP2627-041-Q21A and T2-2022-6512-Q09A from 002 to 007, their last marked integrals being 1/(t^2 - 1), 1/sqrt(4 - t^2), 1/(1 + t^2), 1/(t^2 + 1) and 1/(t^2 - 3^2)"+AG)
pair('07',M+'07-002',M+'07-025','different',"Two methods: 002 is substitution alone, once or twice; 025 substitutes and then splits into partial fractions with constants. Moved: 2023-6531-Q29A from 025 to 002, sin x = t, z = 3/t^2 - 4, int dz/z, no partial-fractions line"+AG)
pair('07',M+'07-010',M+'07-029','different',"Two methods: 010 uses even, odd or 0 to 2a symmetry; 029 replaces x by the sum of the limits less x and adds the two forms. Moved: 2026C-6573-Q32 from 010 to 029, 4 of 5 marks being x to pi - x, the forms added, cos x = t, tan^-1, as 2025-6572-Q32B; its even step is on 029 already in 2023-6532-Q31"+AG)
pair('07',M+'07-019',M+'07-020','different',"Two methods: 019 finds an antiderivative and puts in the limits, or an unknown from the value; 020 uses a property of definite integrals or the sign of a modulus between the limits to save the integration. No row moves; second reader refused 2023-6551-Q11 to 019: |x - 2|/(x - 2) stands beside |x|/x (2025-6511-Q03) and the other modulus rows of 020, and 019 holds none")
pair('08',M+'08-001',M+'08-002','different',"Two methods: 001 integrates a power between limits, doubled where the region is symmetrical; 002 integrates the root of a^2 - x^2 with its sin^-1 antiderivative (circle, ellipse). Moved: 2023-6541-Q33 and T2-2022C-65B6-Q12B from 002 to 001, 2 int_0^a 2 sqrt(ax) dx and 2 int_1^4 2 sqrt(x) dx ending on x^(3/2), the lines of 2026C-6571-Q33A and of A_2 in 2024-6521-Q35 on 001"+AG)
pair('09',M+'09-006',M+'09-007','merge',add=AG)
pair('11',M+'11-004',M+'11-005','different',"Two methods: 004 divides by |b_1 x b_2| for a distance; 005 tests whether the lines meet, or finds the point. Moved: 2023C-65BC-Q35A from 004 to 005, a_2 - a_1 (1), b_1 x b_2 (1), scalar product = 1 != 0 (2), 'Lines are not intersecting' (1), no distance; T2-2022-6541-Q10B on 005 prints the same lines, 1/2, 1 1/2, scalar product 0 (1/2), verdict (1/2)"+AG)
pair('11',M+'11-015',M+'11-026','different',"Two methods: 015 uses the squares of the direction cosines adding to one; 026 finds a direction perpendicular to two lines. Moved: 2023-6512-Q07 from 015 to 026, perpendicular to the x-axis and the z-axis, the given of 2024C-65S3-Q17, with the same answer, the y-axis direction"+AG)
pair('13',M+'13-006',M+'13-031','different',"Two methods: 006 lists the values and finds each probability from counted outcomes or draws, with the mean where asked; 031 is a count in repeated independent trials, products over the trials with the number of arrangements, distribution alone. 2024-6553-Q31 has a marked mean (1/2), T2-2022-6511-Q05 draws without replacement (3/5 x 2/4), so both stay on 006; the paired 031 rows have replacement and no mean in their demand. No row moves; second reader refused n 1 of the chapter's changes: the six rows of 006 without a mean count pairs or draw without replacement, so they are not 031's either")
pair('13',M+'13-014',M+'13-037','merge',add=AG)
pair('13',M+'13-021',M+'13-048','different',"Two methods: 021 needs the complement of the union over P(B'); 048 uses the definition with at most one difference first. Moved: 2025-6571-Q17 from 021 to 048, (5/7 - 4/7)/(5/7) = 1/5, key (D), no union used, the difference step of 2023-6523-Q03 on 048"+AG)
for cc in touched:
    print(subprocess.run(['python3',T,'join','--chapter',cc],capture_output=True,text=True).stdout.strip(),'|',subprocess.run(['python3',T,'check','--chapter',cc],capture_output=True,text=True).stdout.strip())
# leftovers
for cc in touched:
    for r in csv.DictReader(open(A+f'CODEPAIRS-CH{cc}.csv')):
        if r['ruling'] not in('different','merge'): print('LEFT',cc,r)
    for r in csv.DictReader(open(A+f'CH{cc}__RULINGS.csv')):
        if r['ruling'] in('move','merge','split') and 'second reader' not in r['reason']: print('LEFT R',cc,r)
