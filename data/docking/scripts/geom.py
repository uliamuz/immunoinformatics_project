import sys, numpy as np
from collections import defaultdict, Counter
from scipy.spatial import cKDTree
ch=defaultdict(list)
for line in open(sys.argv[1]):
    if line.startswith('ATOM'):
        ch[line[21]].append((int(line[22:26]),line[17:20].strip(),line[12:16].strip(),
            np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])))
ra,la=ch['A'],ch['B']
rx=np.array([a[3] for a in ra]); lx=np.array([a[3] for a in la])
pairs=cKDTree(rx).query_ball_point(lx,4.5)
cr=sorted({ra[j][0] for p in pairs for j in p}); cl=sorted({la[i][0] for i,p in enumerate(pairs) if p})
print(f"Атомных контактов <4.5 A: {sum(len(p) for p in pairs)}")
print(f"Интерфейс: {len(cr)} остатков TLR-3  /  {len(cl)} остатков вакцины")
nm={a[0]:a[1] for a in ra}
print(f"\nОстатки TLR-3 в интерфейсе:\n  " + ", ".join(f"{nm[i]}{i}" for i in cr))
print(f"\nОстатки вакцины в интерфейсе:\n  {cl}")
seg=lambda n:'N-конец 26-200' if n<200 else ('середина 200-450' if n<450 else 'C-конец 450-696')
print("\nРаспределение по соленоиду LRR:", dict(Counter(seg(n) for n in cr)))
ca=np.array([a[3] for a in ra if a[2]=='CA']); c0=ca.mean(0)
U,S,Vt=np.linalg.svd(ca-c0); e1,e2=Vt[0],Vt[1]
P=np.c_[(ca-c0)@e1,(ca-c0)@e2]
A=np.c_[2*P,np.ones(len(P))]; b=(P**2).sum(1)
s=np.linalg.lstsq(A,b,rcond=None)[0]; cen=s[:2]; rad=np.sqrt(s[2]+cen@cen)
print(f"\nПодкова LRR: радиус {rad:.1f} A, разброс CA вокруг окружности {np.std(np.linalg.norm(P-cen,axis=1)-rad):.1f} A")
proj=lambda v: np.array([(v-c0)@e1,(v-c0)@e2])
d_lig=np.linalg.norm(proj(lx.mean(0))-cen)
d_int=np.linalg.norm(proj(np.array([a[3] for a in ra if a[0] in cr]).mean(0))-cen)
print(f"От центра кривизны: интерфейс {d_int:.1f} A, центроид вакцины {d_lig:.1f} A  (смещение {d_lig-d_int:+.1f} A)")
print("СТОРОНА:", "вогнутая (внутрь подковы)" if d_lig<d_int else "выпуклая (снаружи)")
