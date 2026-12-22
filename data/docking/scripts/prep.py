import sys
inp,out=sys.argv[1],sys.argv[2]
kept=[];h=0
for line in open(inp):
    if not line.startswith('ATOM'): continue
    an=line[12:16]
    nm=an.strip()
    # element: old-style names like 1HD2 start with a digit
    el='H' if (nm[0].isdigit() and 'H' in nm) or nm[0]=='H' else nm[0]
    if el=='H': h+=1; continue
    kept.append((line,an,el))
print("Удалено водородов:",h)
print("Осталось тяжёлых атомов:",len(kept))
with open(out,'w') as f:
    for n,(line,an,el) in enumerate(kept,1):
        f.write(f"ATOM  {n:>5} {an}{line[16:54]}{1.00:>6.2f}{0.00:>6.2f}          {el:>2}\n")
    f.write("TER\nEND\n")
# sanity
res={}
for line,an,el in kept: res[int(line[22:26])]=line[17:20]
print("Остатков:",len(res),"| нумерация",min(res),"-",max(res))
bb=sum(1 for l,a,e in kept if a.strip() in ('N','CA','C','O'))
print("Атомов остова:",bb,"| ожидалось ~",len(res)*4)
