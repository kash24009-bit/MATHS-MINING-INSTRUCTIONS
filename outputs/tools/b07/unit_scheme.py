"""unit_scheme.py <pid> <code> <fid> <pages> [origin pid] : writes UNIT.md, the whole brief of an S5 unit"""
import sys,re; sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; pid,code,fid,pp=sys.argv[1:5]; op=sys.argv[5] if len(sys.argv)>5 else ''
I=[r for r in K.table(V,'l1/INSTANCES.csv') if r['paper_id']==pid]
short=lambda r:r['instance_id'][len(pid)+1:]
org=[short(r) for r in I if r['rel']=='origin']; sh=[f"{short(r)} <- {r['rel_to'][len(pid)-4:] if False else r['rel_to']}" for r in I if r['rel']=='shuffle']
n=max(int(e['errata_id'][-3:]) for e in K.table(V,'l1/ERRATA.csv',errata=False) if e['errata_id'].startswith('ER-B07-'))+1
e=max(int(f['formula_id'].rsplit('-',1)[1]) for f in K.table(V,'l1/FORMULAE.csv') if f['formula_id'].startswith(f'EQ-{pid}-'))+1
F={f['paper_id']:f['file_id'] for f in K.table(V,'l1/FILES.csv') if f['kind']=='MS' and f['year']=='2022'}
srcs=sorted({r['rel_to'].split('-Q')[0] for r in I if r['rel']=='shuffle'})
L=[f'# Unit {pid} · stage S5 · scheme {code} ({fid}, {pp} pages, answers from p3) · batch 7','',
 'Read /home/claude/render/BRIEF-SCHEME-2022.md first and follow it.',
 f'Worksheet: /home/claude/render/{pid}-S5/PREP.md (renders and drafts go in /home/claude/render/{pid}-S5/).',
 f'Lines for the {len(org)} `rel` origin rows of this paper: {", ".join(org)}.']
if sh: L+=['Shuffled rows ('+str(len(sh))+'), each compared with the lines of its origin set\'s scheme on the images, mark by mark ('+', '.join(f'{s} = scheme {F.get(s)}, its lines are the STEP-AWARDS rows of {s}, its bands in /home/claude/render/{s}-S5/' for s in srcs)+'); own lines only where this scheme prints a different value, line or mark split:','- '+'; '.join(sh)+'.',
 'Settled by the 65/1/2 reader, follow it: the same amounts standing beside other lines are a different print (own lines); a printed slip or a different working line gets own lines; missing hats, spacing, or notation of the same value (brackets for modulus bars on a positive quantity) alone keep the link.']
L+=['Row style: STEP-AWARDS and result rows of T2-2022-6511 (K.table).',f'Next free ids: EQ-{pid}-{e:03d}; ER-B07-{n:03d} (scheme file status, then on from there). Calibration: yes.',f'Check with `python3 /home/claude/mat_gate.py check {pid} --stage S5`.']
open(f'/home/claude/render/{pid}-S5/UNIT.md','w').write('\n'.join(L)+'\n'); print('origin',len(org),'shuffle',len(sh),'| EQ',e,'ER',n)
