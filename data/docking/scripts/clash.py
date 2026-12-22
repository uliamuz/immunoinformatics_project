import numpy as np
from scipy.spatial import cKDTree
A=[];B=[]
for l in open('/home/claude/work/complex_AB.pdb'):
    if not l.startswith('ATOM'): continue
    el=l[76:78].strip() or l[12:16].strip()[0]
    rec=(int(l[22:26]),l[17:20].strip(),l[12:16].strip(),el,
         np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]))
    (A if l[21]=='A' else B).append(rec)
xa=np.array([r[4] for r in A]); t=cKDTree(xa)
bins={'<2.0 A (грубое перекрытие)':0,'2.0-2.2':0,'2.2-2.4':0,'2.4-2.6':0}
worst=[]
for rb in B:
    for j in t.query_ball_point(rb[4],2.6):
        ra=A[j]; d=np.linalg.norm(ra[4]-rb[4])
        worst.append((d,f"{ra[1]}{ra[0]}:{ra[2]}",f"{rb[1]}{rb[0]}:{rb[2]}"))
        if d<2.0: bins['<2.0 A (грубое перекрытие)']+=1
        elif d<2.2: bins['2.0-2.2']+=1
        elif d<2.4: bins['2.2-2.4']+=1
        else: bins['2.4-2.6']+=1
print("Сближения тяжёлых атомов на интерфейсе:")
for k,v in bins.items(): print(f"  {k}: {v}")
print("\nСамые короткие:")
for d,a,b in sorted(worst)[:8]: print(f"  {d:.2f} A   {a:>16} --- {b}")
# recount H-bonds excluding clashes
pol=lambda e: e in ('N','O')
hb=0
for rb in B:
    for j in t.query_ball_point(rb[4],3.5):
        ra=A[j]; d=np.linalg.norm(ra[4]-rb[4])
        if pol(ra[3]) and pol(rb[3]) and 2.4<=d<=3.5: hb+=1
print(f"\nВодородных связей после исключения перекрытий (2.4-3.5 A): {hb}")
