import json
h=[
("tunnel-end",["editor","decorator","reviewer"],"The tunnel's north-west end is closed with a wall line (E-01): the 3D shape stops there, with only empty background behind it, and the data has no exit or passage there. If people do come in here, open it (wall-8) and add a short way past it.",{"box":[464,824,512,840]},None),
("north-gate",["editor","decorator","reviewer"],"A shut metal gate with two leaves stands across the north ramp at the arena's edge (px 1111-1134, 951). It is no door in the data. The way is drawn open, because the only exit, z1s6, lies on the platform behind it. Does this gate open, and when? It could become a marker.",{"box":[1104,944,1140,960]},None),
("north-barrier",["editor","decorator","reviewer"],"Door _1s5 of the data is the metal piece at the foot of the north ramp, where the narrow bridge starts. No picture shows whether it moves. The way is left open there; it could become a marker.",{"box":[1108,880,1136,900]},None),
("south-gate",["editor","decorator","reviewer"],"The same kind of gate closes the south ramp (px 1110-1134, 1096). The data has neither a door nor an exit there, so it is a wall line (E-01).",{"box":[1104,1088,1140,1104]},None),
("south-part",["decorator","reviewer"],"South ramp, bridge and platform: nobody reaches them in the data, so their lines are pale (F-03). The north side has the same shape but full lines, as the exit is there. The difference is meant.",{"box":[1096,1097,1150,1245]},True),
("low-ways",["editor","decorator","reviewer"],"The two low rock islands with their ways west lie at lava level, more than 10 yalm below the arena, and nobody reaches them. They are drawn as floor with pale lines (F-03). There is no game map to say whether they should show at all. At x 919-936 the north one runs under the cave's rock wall.",{"box":[828,780,1178,1266]},True),
("exit-place",["decorator","reviewer"],"Exit z1s6 lies on the north round platform, and no way goes on beyond it: only lava. So there is no floor in context and the rim is closed. Its default arrow points east over the lava; place it so that it does not promise a way there.",{"box":[1096,806,1148,858]},None),
("cave-lava",["editor","decorator","reviewer"],"Not drawn: the cave's far rock walls and the edge of the lava. The square edges of the lava are only the end of its surface. The twelve round towers and the rock spikes in the lava are left to the decorator as landmarks.",{"box":[680,750,1400,1300]},None),
("gong",["decorator","reviewer"],"Door _1s8 is the gong under its arch at the arena's east side and leads nowhere, so no opening is drawn. The unseen wall 6 to 10 px inside the east rim has no line of its own. The posts and the gong are the decorator's.",{"box":[1148,1000,1188,1048]},None),
("rims",["reviewer"],"The lines of the bridge hall and the arena follow the real edge of the rock. Unseen walls stop people a few px inside it; a second line that close would be hard to read.",{"box":[880,950,1190,1100]},None),
("tunnel-bank",["reviewer"],"The rock bank along the north side of the tunnel at E-7 is about 2 yalm high and at most about 10 px wide, so it has no line (W-05).",{"box":[592,880,640,897]},None),
]
out=[]
for i,f,t,a,m in h:
    e={"id":i,"for":f,"text":t,"applies_to":a}
    if m: e["meant"]=True
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Navukgo Execution Chamber (64/101), round r0

There were no remarks and no findings. There is no game map, so all shapes come from the texture and height maps and the 3D view.

## Drawn
- The tunnel, the stone frame of door _1s2 (open, about 20 px wide), the bridge hall, the arena, and both side ramps with their bridges and round platforms.
- Rock has natural lines and natural floor. The door frame, the metal bridges, the paved platforms and the south gate are built.
- The two low ways at lava level and the whole south side have pale lines: nobody reaches them in the data.

## Moved or left out on purpose
- The lines of the hall and the arena run along the real edge of the rock, a little outside the traced ones.
- Small nooks on the tunnel's south side, and the low bank along its north side at E-7.
- The traced lines along the square ends of the lava, and the short one at the gong.
- The cave's far walls and the edge of the lava. Towers, posts, gong and rock spikes are left to the decorator.

## Unsure
- **North-west end of the tunnel.** Closed, as the data has no exit there. If people come in here, it must be open.
- **North gate.** A shut gate that is no door in the data. Left open, as the only exit lies behind it.
- **Door _1s5.** It may be a barrier that moves. Left open.
- **South gate.** Drawn as a wall line, as the data has neither a door nor an exit there.
- **Low ways.** Drawn pale; an editor may prefer to leave them out.
""")
