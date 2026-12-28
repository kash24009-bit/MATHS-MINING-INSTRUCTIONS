import sys,csv,os; sys.path.insert(0,'/home/claude'); import pyqkit as K
V='/home/claude/vault'; pid=sys.argv[1]; p=f'{V}/work/{pid}__INSTANCES.csv'
I={r['instance_id']:r for r in K.table(V,'l1/INSTANCES.csv')}
rows=list(csv.DictReader(open(p))) ; n=0
F=['givens','unknown','stem','options','command_verb','topic_id','q_type','chapter','marks_part','q_marks_printed','syllabus_status','has_figure','wants_figure','wants_graph']
for r in rows:
    if r['rel']!='shuffle': continue
    o=I[r['rel_to']]
    for f in F:
        if r[f]!=o[f]:
            print(r['instance_id'],f,'|',r[f][:120],'<>',o[f][:120])
            if f=='givens' and '--fix' in sys.argv: r[f]=o[f]; n+=1
if n:
    w=csv.DictWriter(open(p,'w',newline=''),fieldnames=rows[0].keys(),lineterminator='\n'); w.writeheader(); w.writerows(rows); print('fixed',n)
print('checked',sum(r['rel']=='shuffle' for r in rows))
