import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from prody import *
confProDy(verbosity='none')
st=parsePDB('/home/claude/work/complex_imods.pdb')
ca=st.select('name CA')
print("Cα-атомов:", ca.numAtoms())
anm=ANM('complex'); anm.buildHessian(ca, cutoff=15.0, gamma=1.0)
anm.calcModes(n_modes=20)
ev=anm.getEigvals()
print("Первые 10 собственных значений:", np.round(ev[:10],4))
print(f"Eigenvalue первой нетривиальной моды: {ev[0]:.4f}")
print(f"Отношение mode2/mode1: {ev[1]/ev[0]:.2f}")
sq=calcSqFlucts(anm)
bf=sq/sq.mean()
ch=ca.getChids(); rn=ca.getResnums()
np.savetxt('anm_fluctuations.csv',
   np.c_[np.arange(1,len(bf)+1), rn, bf],
   delimiter=',', header='index,resnum,relative_fluctuation', comments='', fmt=['%d','%d','%.4f'])
# interface residues of TLR3
site=[39,60,64,84,108,110,156,134]
iface=[33]  # placeholder
mA=(ch=='A')
print(f"\nСредняя подвижность: цепь A {bf[mA].mean():.3f}, вакцина {bf[~mA].mean():.3f}")
sel=[i for i in range(len(bf)) if ch[i]=='A' and rn[i] in site]
print(f"Подвижность остатков сайта связывания {site}: {bf[sel].mean():.3f}")
print(f"  (ниже среднего по цепи A в {bf[mA].mean()/bf[sel].mean():.2f} раза)")
# plot
fig,ax=plt.subplots(2,1,figsize=(11,7),height_ratios=[2,1])
x=np.arange(len(bf))
ax[0].plot(x[mA],bf[mA],lw=.8,color='#2e7d32',label='TLR-3 (цепь A)')
ax[0].plot(x[~mA],bf[~mA],lw=.8,color='#ef6c00',label='вакцина (цепи B,C)')
for i in sel: ax[0].axvline(i,color='#1565c0',lw=1.2,alpha=.55)
ax[0].set_ylabel('относительная подвижность'); ax[0].legend(frameon=False)
ax[0].set_title('ANM: профиль подвижности по остаткам (аналог B-факторов / RMSF)')
ax[0].set_xlim(0,len(bf)); ax[0].margins(x=0)
ax[1].bar(range(1,21),ev[:20],color='#455a64')
ax[1].set_xlabel('номер моды'); ax[1].set_ylabel('eigenvalue')
ax[1].set_title('Спектр собственных значений (первые 20 мод)')
ax[1].set_xticks(range(1,21))
plt.tight_layout(); plt.savefig('anm_profile.png',dpi=200)
print("\nГрафик сохранён.")
