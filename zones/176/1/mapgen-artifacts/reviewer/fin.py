import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three hollows of the new remark are ponds with the edges it asks for, and five more hollows of the brief's table are ponds too; the largest lies across the way to map 2 and still reads as a way. All doors, exits and passages are open, and the ledges and red arrows of the two climbing tunnels are kept. Only two low points are left: the brief's small water in the plank chamber is not drawn, and one pond runs up to 2 px past its shore."
d['remarks']={"cartographer:hollows-with-water":"followed: the two hollows in J-12 are green ponds inside their old lines; in H-7 the shore is a light line on the asked points and the wall stays in the east and south; no brown, no old rim and no floor on the shelf. The shore starts on the wall at (1060,893), as the first two points lie along that wall, which is fine"}
d['new']=[
{"role":"cartographer","cell":"C-6/c3","box":[391,691,446,780],"ids":["floor-1","ledge-43","wall-15"],"severity":"low","category":"missing",
 "title":"The water beside the planks is drawn as floor",
 "text":"The brief's table 'Hollows with water' lists (397,775), deep water, about 24 by 12 px, and W-12 asks that each hollow of that table is a pond. The map has plain floor there. You asked the editor how far the water goes, and that question stays open: the water mark ends at y 768, where the data is cut, and the ground north of it has no mark and is measured at -27.7, against -28.5 to -28.0 for the water. My reading, which is no proof: it is one pond, as the texture shows the same dark gravel on both sides of y 768 without a break, the same gravel as in the seven other places where the data has water. Nobody gets onto this ground, so a pond closes no way. Right, unless the editor says otherwise: take the floor out of the whole low ground between ledge-43 and the rock wall wall-15, keep both lines as its edge, draw no line at y 768, and tell the decorator to fill it with rm-f-pond. The planks and the steps stay as they are. Also in: C-5."},
{"role":"cartographer","cell":"H-7/c4","box":[1034,938,1046,960],"ids":["floor-1","wall-41"],"severity":"low","category":"correctness",
 "title":"The pond runs up to 2 px past its shore",
 "text":"Between (1032,938) and (1043,959) the floor's edge goes by (1036,945) and (1036,947), but the shore wall-41 by (1038,947). The decorator filled the strip between, so at high zoom a sliver of green shows on the floor side of the line. Right: floor-1 follows the points of wall-41 there, (1032,938), (1038,947), (1043,959). The shore itself is right, as the remark gives it. The edge of the fill pond.central then has to follow the same points; tell the decorator in your handoff."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r[r.index('## Routes'):r.index('## Unsure')]
r=r.replace('Game map beside the map: every way and rock of it is there. Its three green hollows are brown pits here; see below.','Game map beside the map: every way and rock of it is there, and its three green hollows are green here too. The five other ponds are not on it; they come from the floor data (W-12).')
r=r.replace('door _4w5: K-12, L-12, L-13, M-14, N-14, O-14. Open.','door _4w5: K-12, L-12, L-13, M-14, N-14, O-14. The way leads through the new pond, from shore to shore; both shores are light lines, so it reads as open.')
r=r.replace('only lead down here.','only lead down here. The new pond at its foot leaves dry floor beside the rock in the middle.')
r=r.replace('H-6, door _4w0, H-5, G-4','H-6, door _4w0, H-5, G-5, G-4')
r="""# Review r0 of the regeneration run, map 176/1, Sea Serpent Grotto

All 82 cells are looked at. The new remark hollows-with-water is followed, and the four older remarks still hold. Eight ponds are drawn: the three of the remark and five more from the brief's table. I compared all but the two in J-12 with the texture, and they lie on its dark gravel. Two low findings are new, both for the cartographer; nothing else is open.

"""+r+"""## Unsure

- **Water in the plank chamber (C-6).** The data marks only a small strip as water and stops at a cut. I ask for one pond over the whole low ground, because the gravel is the same on both sides, but its northern part is measured a little higher and has no mark. An editor who knows the place should settle it, for map 176/3 as well.
- **Small patches in M-13 to N-14.** Five or six patches of the same gravel have the water mark but are not in the brief's table of hollows. The largest is about 25 by 35 px. The cartographer asked the editor; I raise nothing until there is an answer.
- **The five ponds beyond the remark.** They rest on the floor data and the rule of 2026-12-31. The game map shows plain ground there, and I know of nobody who saw that water in the game.
- **Pond in M-10.** It is drawn up to the top of the drop, so the rock face between, about 10 px wide, shows as water. The red arrow's head therefore lies on the water. I find it readable.
- **Plank deck edge, ledge-43.** Kept, as in the last run; map 176/3 should look the same.
- **Drops listed by the tool.** 24 edges of 1.0 to 1.4 yalm beside walked floor have no line. The six along y 652 are the plank stage and are meant. Several others lie at the rims of the new ponds. I did not measure each one.
- **Loose end listed by lint.** ledge-45 ends free, as the remark asks.
"""
open('out/report.md','w').write(r)
print(len(d['coverage'])); print(r[:3500])
