import sys, numpy as np
from scipy.spatial import cKDTree
from collections import defaultdict
RAD={'C':1.70,'N':1.55,'O':1.52,'S':1.80}
A=[];B=[]
for l in open(sys.argv[1]):
    if not l.startswith('ATOM'): continue
    el=l[76:78].strip() or l[12:16].strip()[0]
    rec=(l[21],int(l[22:26]),l[17:20].strip(),l[12:16].strip(),el,
         np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]))
    (A if l[21]=='A' else B).append(rec)
xa=np.array([r[5] for r in A]); xb=np.array([r[5] for r in B])

def sasa(X,els,probe=1.4,n=200):
    r=np.array([RAD.get(e,1.7) for e in els])+probe
    g=np.arange(n)+0.5; phi=np.arccos(1-2*g/n); th=np.pi*(1+5**0.5)*g
    S=np.c_[np.cos(th)*np.sin(phi),np.sin(th)*np.sin(phi),np.cos(phi)]
    t=cKDTree(X); tot=np.zeros(len(X))
    for i in range(len(X)):
        nb=[j for j in t.query_ball_point(X[i],r[i]+r.max()) if j!=i]
        pts=X[i]+S*r[i]
        if nb:
            d=np.linalg.norm(pts[:,None,:]-X[nb][None,:,:],axis=2)
            acc=(d>=r[nb][None,:]).all(1)
        else: acc=np.ones(n,bool)
        tot[i]=4*np.pi*r[i]**2*acc.sum()/n
    return tot
ea=[r[4] for r in A]; eb=[r[4] for r in B]
sa=sasa(xa,ea).sum(); sb=sasa(xb,eb).sum()
sab=sasa(np.vstack([xa,xb]),ea+eb).sum()
print(f"Площадь контакта (BSA): {(sa+sb-sab)/2:.0f} A^2")

pol=lambda e: e in ('N','O')
ta=cKDTree(xa)
hb=[];sb_=[];nb=0
CHG_POS={('LYS','NZ'),('ARG','NH1'),('ARG','NH2'),('ARG','NE'),('HIS','ND1'),('HIS','NE2')}
CHG_NEG={('ASP','OD1'),('ASP','OD2'),('GLU','OE1'),('GLU','OE2')}
for i,rb in enumerate(B):
    for j in ta.query_ball_point(rb[5],3.9):
        ra=A[j]; d=np.linalg.norm(ra[5]-rb[5])
        if pol(ra[4]) and pol(rb[4]) and d<=3.5:
            hb.append((f"{ra[2]}{ra[1]}:{ra[3]}",f"{rb[2]}{rb[1]}:{rb[3]}",d))
            if ((ra[2],ra[3]) in CHG_POS and (rb[2],rb[3]) in CHG_NEG) or \
               ((ra[2],ra[3]) in CHG_NEG and (rb[2],rb[3]) in CHG_POS):
                sb_.append((f"{ra[2]}{ra[1]}",f"{rb[2]}{rb[1]}",d))
        else: nb+=1
print(f"Водородных связей (N/O...N/O <=3.5 A): {len(hb)}")
print(f"  из них солевых мостиков: {len(sb_)}")
print(f"Невалентных контактов (<3.9 A): {nb}")
print("\nВодородные связи:")
for a,b,d in sorted(hb,key=lambda x:x[2]): print(f"  {a:>16} --- {b:<16} {d:.2f} A")
