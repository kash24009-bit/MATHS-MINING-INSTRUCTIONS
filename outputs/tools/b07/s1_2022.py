import sys,csv; sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'
F={f['file_id']:f for f in K.table(V,'l1/FILES.csv')}
R=list(csv.DictReader(open('/home/claude/render/S1-2022/S1-2022-IDENTITY.csv')))
dig=lambda c:c.replace('/','')
ms={r['qp_code']:r['file_id'] for r in R if r['kind']=='MS'}
out=[]; n=0
def er(fid,field,new,ev):
    global n
    old=F[fid].get(field,'')
    if old==new: return
    n+=1; out.append(dict(errata_id=f'ER-B07-{n:03d}',file='l1/FILES.csv',row_id=fid,field=field,old=old,new=new,reason='S1 identity from p1 image at B07',evidence=ev[:240],batch='7'))
for r in R:
    f=F[r['file_id']]; ev='; '.join(r['evidence'].split('\n'))
    comp=r['exam_or_supplementary'].startswith('COMP'); c=r['qp_code']
    zipn=f['where']; repo='MATHS-2022-COMP-AND-PYQS' if r['kind']=='QP' else 'MATHS-MS-2022'
    if r['kind']=='QP':
        pid=('T2-2022C-' if comp else 'T2-2022-')+dig(c)
        s=ms.get(c) or (ms['65B'] if c=='65/B/5' else None)
        er(r['file_id'],'kind','QP',ev); er(r['file_id'],'exam','COMPT' if comp else 'T2',ev)
        er(r['file_id'],'paper_code',c,ev); er(r['file_id'],'paper_id',pid,ev)
        if c=='65/B/6': ye=f'pdf-meta:2022; series-word:%BAB%/C (compartment, as the 65/6 papers); zip-identity:{repo}/{zipn.replace("zip:","")} (its compartment siblings 65/6/1-3 take 2022 Term II from their same-code schemes); no scheme supplied'
        else: ye=f'pdf-meta:2022; scheme-year:2022 Term II (same code, header of {s}; no session printed); zip-identity:{repo}/{zipn.replace("zip:","")}'
        er(r['file_id'],'year_evidence',ye,ev)
        er(r['file_id'],'note',f'identity confirmed on p1 image at B07 (series {r["series_word"]}, set {r["set_no"]}); the paper prints no year and no term'+('; no text layer: '+('true scan 200-206 ppi' if 'scan' in r['text_layer'] else 'vector outlines, no fonts') if r['text_layer'].startswith('n') else ''),ev)
        er(r['file_id'],'status','IN-PROGRESS',ev)
    elif c=='465':
        er(r['file_id'],'kind','OTHER',ev); er(r['file_id'],'paper_code','465',ev); er(r['file_id'],'paper_id','',ev)
        er(r['file_id'],'note','Applied Mathematics (241), another subject: registered out of scope, never mined and never matched to a paper (her decision 2026-12-28, MAT-2022-PROMPT G3); the cover prints "MATHEMATICS (SUBJECT CODE - 041)" but PAPER CODE 465, and p3 prints "MATHEMATICS (Subject Code-241)", "[Paper Code: 465]"',ev)
    else:
        cc='65/B/5' if c=='65B' else c
        pid=('T2-2022C-' if comp else 'T2-2022-')+dig(cc)
        er(r['file_id'],'exam','COMPT' if comp else 'T2',ev)
        er(r['file_id'],'paper_code',cc,ev); er(r['file_id'],'paper_id',pid,ev)
        hd=r['scheme_header'].split(' | ')[0]
        er(r['file_id'],'year_evidence',f'printed:2022 Term II (p1 header "{hd}"); no session printed; pdf-meta:2022',ev)
        nt=f'identity confirmed on p1 image at B07 (marking scheme, code {c}; header 2022 Term II)'
        if c=='65B': nt+='; prints only 65B; matched to 65/B/5 by its answers to Q2, Q5, Q13, Q14; fit to T2-2022-65B5 to be proved on the images at S5 (MAT-2022-PROMPT G4)'
        er(r['file_id'],'note',nt,ev)
w=csv.DictWriter(open(V+'/work/S1-2022__ERRATA.csv','w',newline=''),fieldnames=['errata_id','file','row_id','field','old','new','reason','evidence','batch']); w.writeheader(); w.writerows(out)
print(n)
