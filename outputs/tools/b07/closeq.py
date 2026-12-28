"""closeq.py Q-186 "<settlement text>" : closes a queue item in place"""
import sys,re
p='/home/claude/vault/QQUEUE.md'; q,txt=sys.argv[1:3]; L=open(p).read().split('\n'); n=0
for i,l in enumerate(L):
    if l.startswith(f'- [{q} ') and '· open' in l.split(']')[0]:
        L[i]=l.replace('· open','· closed',1)+f' → {txt}'; n+=1
open(p,'w').write('\n'.join(L)); print(q,'closed' if n==1 else f'NOT closed ({n})')
