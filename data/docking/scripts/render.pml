load /home/claude/work/complex_AB.pdb, cx
hide everything
bg_color white
set ray_opaque_background, 1
set cartoon_transparency, 0
set antialias, 2
set ray_shadows, 0
set specular, 0.2
set cartoon_fancy_helices, 1

select rec, cx and chain A
select lig, cx and chain B
show cartoon, rec or lig
color palegreen, rec
color orange, lig

# key TLR3 residues of the dsRNA N-terminal site
select site, rec and resi 39+60+64+84+108+110
select hot, rec and resi 156+134
show sticks, (site or hot) and not (name C+N+O)
color marine, site and elem C
color red, hot and elem C
set cartoon_side_chain_helper, 1

# --- view 1: down the horseshoe axis
orient rec
png fig1_axis.png, width=1500, height=1150, dpi=300, ray=1
turn y, 90
png fig2_side.png, width=1500, height=1150, dpi=300, ray=1
turn y, 90
png fig3_back.png, width=1500, height=1150, dpi=300, ray=1
