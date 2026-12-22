hbd3="GIINTLQKYYCRVRGGRCAVLSCLPKEEQIGKCSTRGRKCCRRKK"
ctl=["EKRRLRLGL","TRLSITPVR","EYLPVGPAV","AIMISIRPK","SYRPRDTDI","KLMDRGRQV"]
htl=["LGFFLMDNPAFAGGA","GVEGKKWKRMAANQK","DPALGFFLMDNPAFA","DTKFIIVFALTRGNK","IVFALTRGNKIIKAS","TKFIIVFALTRGNKI"]
bc=["VDLKSVAMNANTVRLEPS","LKVENYPPEMMCMAFG","EGRVMNILSYRPRDTDIS","PVDLRCKAEDLVSEVWFGLK","GEVVVSYGGMRVRPKCYGFS","GMRVRPKCYGFSRMMATL"]
s="M"+hbd3+"EAAAK"+"".join(e+"AAY" for e in ctl)+"".join(e+"GPGPG" for e in htl)+"KK".join(bc)+"HHHHHH"
m={'G':57.0519,'A':71.0788,'S':87.0782,'P':97.1167,'V':99.1326,'T':101.1051,'C':103.1388,
'L':113.1594,'I':113.1594,'N':114.1038,'D':115.0886,'Q':128.1307,'K':128.1741,'E':129.1155,
'M':131.1926,'H':137.1411,'F':147.1766,'R':156.1875,'Y':163.1760,'W':186.2132}
mw=sum(m[c] for c in s)+18.01524
def charge(pH):
    q=10**7.5/(10**7.5+10**pH) - 10**pH/(10**3.55+10**pH)
    for aa,pk,sign in [('K',10.0,1),('R',12.0,1),('H',5.98,1),('D',4.05,-1),('E',4.45,-1),('C',9.0,-1),('Y',10.0,-1)]:
        n=s.count(aa)
        q += n*(10**pk/(10**pk+10**pH)) if sign>0 else -n*(10**pH/(10**pk+10**pH))
    return q
lo,hi=0.0,14.0
for _ in range(100):
    mid=(lo+hi)/2
    if charge(mid)>0: lo=mid
    else: hi=mid
print("Длина:", len(s))
print(f"MW: {mw:.2f}   (в статье 40434.68)")
print(f"pI: {(lo+hi)/2:.2f}   (в статье 10.19)")
print("Asp+Glu (отриц.):", s.count('D')+s.count('E'), " (в статье 25)")
print("Arg+Lys (полож.):", s.count('R')+s.count('K'), " (в статье 67)")
open('/home/claude/work/vaccine_369.fasta','w').write(">vaccine_369aa_Tao2024\n"+"\n".join(s[i:i+60] for i in range(0,len(s),60))+"\n")
print("\nFASTA сохранён.")
