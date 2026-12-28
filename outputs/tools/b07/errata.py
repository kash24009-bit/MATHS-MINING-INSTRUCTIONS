"""errata.py <unit> <json file of [ {file,row_id,field,new,reason,evidence} ]> : writes V/work/<unit>__ERRATA.csv with next free ids and the current (errata-applied) old value"""
import sys,csv,json,re; sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; unit=sys.argv[1]; items=json.load(open(sys.argv[2])); N='7'
key={'l1/FILES.csv':'file_id','l1/INSTANCES.csv':'instance_id','l1/FIGURES.csv':'figure_id','l1/FORMULAE.csv':'formula_id','l1/CASES.csv':'case_id','l1/BLUEPRINTS.csv':'paper_id','l1/STEP-AWARDS.csv':'award_id','j/CLASSIFY.csv':'instance_id'}
ns=[int(e['errata_id'][-3:]) for e in K.table(V,'l1/ERRATA.csv',errata=False) if e['errata_id'].startswith('ER-B07-')]
n=max(ns or [0]); out=[]; tabs={}
for it in items:
    t=tabs.setdefault(it['file'],{r[key[it['file']]]:r for r in K.table(V,it['file'])})
    old=t[it['row_id']][it['field']]
    if old==it['new']: print('same already',it['row_id'],it['field']); continue
    n+=1; out.append(dict(errata_id=f'ER-B07-{n:03d}',file=it['file'],row_id=it['row_id'],field=it['field'],old=old,new=it['new'],reason=it['reason'],evidence=it['evidence'],batch=N))
w=csv.DictWriter(open(f'{V}/work/{unit}__ERRATA.csv','w',newline=''),fieldnames=['errata_id','file','row_id','field','old','new','reason','evidence','batch']); w.writeheader(); w.writerows(out); print(unit,len(out),'rows',out[0]['errata_id'] if out else '','..',out[-1]['errata_id'] if out else '')
