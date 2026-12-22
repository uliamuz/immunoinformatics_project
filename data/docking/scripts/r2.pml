load /home/claude/work/complex_AB.pdb, cx
hide everything
bg_color white
set ray_opaque_background, 1
set antialias, 2
set ray_shadows, 0
set specular, 0.15
set surface_quality, 1
set transparency, 0.0
select rec, cx and chain A
select lig, cx and chain B
select site, rec and resi 39+60+64+84+108+110

# ---- FIG 4: receptor surface + ligand cartoon
show surface, rec
color grey80, rec
color skyblue, site
show cartoon, lig
color orange, lig
orient rec
# skip

# ---- FIG 5: interface close-up
hide everything
show cartoon, rec or lig
set cartoon_transparency, 0.65
color palegreen, rec
color orange, lig
set cartoon_side_chain_helper, 1
select hb_r, rec and resi 39+60+61+64+84+108+109+110+132+134+156+307+331+335
select hb_l, lig and resi 67+70+74+80+88+171+173+174
show sticks, (hb_r or hb_l) and sidechain
show sticks, (hb_r or hb_l) and name CA
color marine, hb_r and elem C
color tv_orange, hb_l and elem C
set stick_radius, 0.18
distance hb1, rec and resi 132 and name OG, lig and resi 70 and name O
distance hb1, rec and resi 134 and name OG, lig and resi 74 and name O
distance hb1, rec and resi 285 and name N,  lig and resi 171 and name OH
distance hb1, rec and resi 335 and name NZ, lig and resi 173 and name O
distance hb1, rec and resi 331 and name NH1,lig and resi 173 and name O
distance hb1, rec and resi 307 and name OH, lig and resi 174 and name OE2
distance hb1, rec and resi 109 and name O,  lig and resi 80 and name NH1
distance hb1, rec and resi 61 and name O,   lig and resi 88 and name NH2
distance salt, rec and resi 156 and name NE2, lig and resi 67 and name OE1
color black, hb1
color red, salt
set dash_width, 3.0
set dash_gap, 0.35
hide labels, hb1
hide labels, salt
set label_size, 17
set label_color, black
label rec and resi 39+60+64+84+108+110+156 and name CA, "%s%s" % (resn,resi)
orient (rec and resi 39+60+64+84+108+110+156) or (lig and resi 67+70+74+80+88)
zoom (rec and resi 39+60+64+84+108+110+156) or (lig and resi 67+70+80+88), 6
png fig5b_interface.png, width=1500, height=1150, dpi=300, ray=1
