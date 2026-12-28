import csv,sys,collections
sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; W=V+'/work/'; R='/home/user/maths-mining-instructions/outputs/reports/MAT-YEARCHECK-2022.md'
rd=lambda f:list(csv.DictReader(open(f,newline='')))
I=[r for r in K.table(V,'l1/INSTANCES.csv') if r['paper_id'].startswith(('T2-2022'))]
F={r['file_id']:r for r in K.table(V,'l1/FILES.csv')}
sk=collections.Counter(r['instance_id'].rsplit('-Q',1)[0] for r in rd(W+'YC-2022__SKELETON.csv'))
s5=collections.Counter(r['instance_id'].rsplit('-Q',1)[0] for r in rd(W+'YC-2022__SKELETON-S5.csv'))
adj=rd(W+'YC-2022__ADJUDICATE.csv'); mm=collections.Counter(r['instance_id'].rsplit('-Q',1)[0] for r in adj)
KIND={**{f'T2-2022-65{a}{b}':'outline page images, no text layer' for a in '13' for b in '123'},**{f'T2-2022-655{b}':'true scan, about 206 ppi, no text layer' for b in '123'},'T2-2022C-65B6':'visually impaired, outline page images, no text layer','T2-2022-65B5':'visually impaired, born-digital'}
P=sorted({(r['paper_id'],r['paper_code'],r['file_id']) for r in I})
o=['','## Rows checked per paper (computed from the year-check lists and l1/INSTANCES.csv)','| Paper | Code | Kind | Rows in vault | Question rows re-read blind | Scheme parts re-read blind | Differences settled |','|---|---|---|---|---|---|---|']
n=collections.Counter(r['paper_id'] for r in I)
for p,c,f in P: o.append(f"| {p} | {c} | {KIND.get(p,'born-digital')} | {n[p]} | {sk[p]} | {s5[p] if p!='T2-2022C-65B6' else '0 (no scheme exists)'} | {mm[p]} |")
o.append(f"| total | | | {len(I)} | {sum(sk.values())} | {sum(s5.values())} | {sum(mm.values())} |")
sc=[p for p in ('T2-2022-6551','T2-2022-6552','T2-2022-6553')]
o+=['',"The three true scans were re-read whole: "+', '.join(f"65/5/{p[-1]} {sk[p]} of {n[p]} rows" for p in sc)+'. The other seven papers with no text layer were re-read whole too: '+', '.join(f"{c} {sk[p]} of {n[p]}" for p,c,f in P if p in KIND and p not in sc and p!='T2-2022-65B5')+'.',
 f"Every difference ({len(adj)}) was settled on a crop by an adjudicator who also compared all {sum(sk.values())} pairs of readings symbol by symbol; every one is `extractor_right` (powers, limits and number words that the vault keeps in the stem, subtraction signs, digits of a figure id).",
 'Known scheme findings, not errors of reading: Q14 of 65/3/1 and of 65/B/5 prints a set-up before (a) that serves both parts (lines 3 and 1 against the printed 2 and 2, Q-196, Q-214).']
t=open(R).read().split('\n## Rows checked per paper')[0].rstrip('\n')+'\n'
open(R,'w').write(t+'\n'.join(o)+'\n'); print('\n'.join(o))
