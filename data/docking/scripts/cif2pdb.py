import sys
inp,out=sys.argv[1],sys.argv[2]
lines=open(inp,errors='replace').read().splitlines()
# locate _atom_site loop
cols=[];rows=[];i=0
while i<len(lines):
    if lines[i].startswith('_atom_site.'):
        start=i
        while i<len(lines) and lines[i].startswith('_atom_site.'):
            cols.append(lines[i].strip().split('.')[1]); i+=1
        while i<len(lines) and not lines[i].startswith('#'):
            if lines[i].strip(): rows.append(lines[i].split())
            i+=1
        break
    i+=1
i_=lambda n: cols.index(n)
g=lambda r,n: r[i_(n)]
het=sum(1 for r in rows if g(r,'group_PDB')=='HETATM')
chains=sorted(set(g(r,'auth_asym_id') for r in rows))
comps=sorted(set(g(r,'label_comp_id') for r in rows if g(r,'group_PDB')=='HETATM'))
print("Всего атомов:",len(rows)," ATOM:",len(rows)-het," HETATM:",het)
print("Цепи:",chains)
print("Гетероатомы (удаляю):",comps)
kept=[r for r in rows if g(r,'group_PDB')=='ATOM' and g(r,'auth_asym_id')=='A'
      and g(r,'label_alt_id') in ('.','A')]
res=sorted({int(g(r,'auth_seq_id')) for r in kept})
print("\nОстаётся остатков:",len(res)," нумерация",res[0],"-",res[-1])
gaps=[(res[k],res[k+1]) for k in range(len(res)-1) if res[k+1]!=res[k]+1]
print("Разрывы цепи:",gaps if gaps else "нет")
with open(out,'w') as f:
    for n,r in enumerate(kept,1):
        el=g(r,'type_symbol'); an=g(r,'label_atom_id').strip('"')
        nm=(' '+an).ljust(4) if len(an)<4 else an
        f.write(f"ATOM  {n:>5} {nm}{' '}{g(r,'label_comp_id'):>3} A{int(g(r,'auth_seq_id')):>4}    "
                f"{float(g(r,'Cartn_x')):>8.3f}{float(g(r,'Cartn_y')):>8.3f}{float(g(r,'Cartn_z')):>8.3f}"
                f"{1.00:>6.2f}{float(g(r,'B_iso_or_equiv')):>6.2f}          {el:>2}\n")
    f.write("TER\nEND\n")
print("Записано атомов:",len(kept))
