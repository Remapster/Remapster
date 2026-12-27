import re,json
p='out/drawing.svg'; s=open(p).read()
tok={m.group(1):m.group(0) for m in re.finditer(r'^\.([\w-]+)\{.*\}$',open('style/tokens.css').read(),re.M)}
s=re.sub(r'^\.([\w-]+)\{.*\}$',lambda m:tok[m.group(1)],s,flags=re.M)
R={'te6fec':[('M869,890','M870,890'),('838,859"','838,858"')],'tfa6cf':[('M859,890','M858,890'),('838,869"','838,870"')],
'tff635':[('M890,933','M890,934')],'t38413':[('890,923"','890,922"')],
't86d48':[('M933,1030','M934,1030'),('923,1030"','922,1030"')],
't89182':[('M1189,902','M1190,902'),('1210,923"','1210,922"')],'t498eb':[('M1179,902','M1178,902'),('1158,923"','1158,922"')],
't60f86':[('M1158,933','M1158,934'),('1210,933"','1210,934"')],'t22532':[('M1125,1030','M1126,1030'),('1115,1030"','1114,1030"')]}
L=s.split('\n')
for i,rs in R.items():
    k=[n for n,l in enumerate(L) if 'id="wall-%s"'%i in l]; assert len(k)==1
    for a,b in rs:
        assert L[k[0]].count(a)==1,(i,a); L[k[0]]=L[k[0]].replace(a,b)
open(p,'w').write('\n'.join(L))
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
lift="The ring in the middle of the %s hall is the edge of the lift's platform (lift %s), drawn as plain floor by E-10. The platform, 8 yalms wide, fills the shaft but for a strip of about 1 px, so there is no open part to mark as a pit (W-12). The data is open there because the platform moves, and gives its height as %s, below this floor at -16. The low kerb round it, under 1 yalm, and the feet of the stone cage are left out. The game's map shows none of this. It needs the label Elevator."
d['lift-west']['text']=lift%('west','@096','-22.5'); d['lift-east']['text']=lift%('east','@095','-23.5')
for k in 'utwv':
    d['hole-'+k]['text']="The small square is a real hole in the floor (marker drop_%s): people fall through it to a room of map 9/14 below. It is marked as a hole, so compose fills it dark. It is not a pillar and gets no red arrow (W-11, E-09). The game's map leaves it out."%k
d['narrow-doors']['text']="Each passage meets a room through a stone door frame about 3 yalms wide, narrower than the passage, and is drawn at that true width (R-06). The wall ends stop 1 px short of the frame on each side, because their square ends add 1.5 px. The game's map draws the passages open at full width. The free wall ends at these doors are the frames, not gaps to close."
d['no-other-ways']['text']="The brief lists floor ways to 9/12, 9/14 and 9/15. Those at the outer walls of the halls and rooms are solid wall in 3D, so no wall is opened and no floor is drawn past them. Those at (902, 928), (1145, 927), (1184, 890) and (1222, 928) lie in passages of this map, which are drawn open. The ways of this map to others are the two lifts and the four floor holes; people also fall in from 9/12 at land_p and land_q, where the floor is plain."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# 9/13 Pso'Xja, regeneration of 2026-12-27, r0

No remarks and no findings to answer. The ticket asks to bring the drawing to the style guide of today; the last drawing was the starting point.

Changed:
- Doorways (R-06): the square wall ends had closed each of the eight doorways to about 7 px, 2.2 yalms. The ends are pulled back 1 px each, so that 9 px show, 2.8 yalms, for frames about 3 yalms wide.
- The style block in `drawing.svg` now has the values of today's `tokens.css`. The classes in use looked the same before.
- Handoff: the lifts, holes, doors and ways are described by the new rules. The old notes asked for a drop symbol at the holes; they get none (W-11, E-09).

Checked against the style guide and left as it was:
- Walls and floor: laid stone throughout, so built walls and laid floor (W-01, F-01).
- The four floor holes already had the hole mark and no floor; compose fills them up to the line (W-11). From above, the 3D view shows floor below each.
- The lifts stay plain platforms (E-10), with no pit: the platform fills the shaft (W-12).
- Exits: the map has none. The ways to other maps that the brief lists at outer walls are not opened. This run's 3D views show solid wall in the halls and in the rooms looked at.

Left out on purpose, as before: the kerb and cage feet round the lifts, the low step round each room and hall, the half pillars in the two south corridors, and three stray hooks in the traced lines.

Unsure:
- The data gives the lift platforms at -22.5 and -23.5, below this floor at -16. If a lift only passes this hall and never stops here, its ring should be a pit or hole instead of a platform. The data here does not say where it stops.
- The halls keep the many-sided outline of the data; the game map draws them as smooth circles.
- Lint names loose ends at the south rooms' doors: they are door frames.
""")
