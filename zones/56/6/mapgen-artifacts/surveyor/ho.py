import json
A=["cartographer","reviewer"]
B=lambda *b:{"box":list(b)}
h=[
("trims",A,"Two trims. ground is the whole map with the lofts of the six store chambers taken off; lofts is the same map with them on. Outside the chambers both show the same. Take the base from ground and only the lofts from lofts.",B(177,193,290,335)),
("lofts",A,"Each of the six store chambers has two wooden lofts along its side walls, floor at 19.2 yalms over ground at 15.3 to 16.4, each with a stair up from the ground. Under each loft is a store cell with barred fronts. The game map draws each chamber as one plain outline without lofts. Chambers, in map units: [177,209,191,223], [193,209,207,223], [177,241,191,254], [257,289,271,302], [241,305,255,318], [225,321,239,334].",B(177,209,271,334)),
("plateau-edges",A,"The cavern has two levels. Four plateaus at about 14 to 16 yalms stand over a cavern floor of about 2 to 8. Their edges are steep rock, and the game map draws them as walls. The wall lines miss most of these edges, and other tracing settings did not bring them. Take them from the heightmap and the game map. Plateaus, roughly: [222,225,239,239], [210,241,227,255], [257,242,272,258], [241,254,255,270].",B(210,225,272,270)),
("rope-bridges",A,"Two rope bridges at about 13 yalms cross the lower cavern floor from plateau to plateau: [223,234,225,246] north to south and [249,255,263,257] west to east. The game map draws both. They stay in both trims and hide a little floor and water below, which runs on under them.",B(222,234,263,257)),
("rock-pillars",A,"Rocks standing on the cavern floor at [217,220,223,228] and [229,254,236,262]. The game map draws both as closed outlines. The data counts their tops as floor, so the pictures show no gap there. Another rock stands at the east edge, [283,247,290,253]; the piece of it past u 288 lies over the edge of this map's data.",B(217,220,290,262)),
("open-ends",A,"Straight ends of the floor where the data stops are passages, not walls: [214,208,218,210] north to 56/2, [254,198,256.5,202] east to 56/5, and the cavern's whole east side at u 288 to 56/7. The wall lines close the one to 56/5 and it must be open. The game map shows no opening to 56/2 there.",B(214,198,290,270)),
("cavern-water",["cartographer","decorator","reviewer"],"The low pools in the cavern are water in the 3D view (dark, at about -0.5 to 0 yalms), though brief.md says the game map has none. The game map tints them slightly grey at [220,250,237,262] and along the east way [268,250,288,264]. The water surface has stepped edges in the data; the shore is the rock edge round it.",B(219,218,288,264)),
("cliff-top",["reviewer"],"Marked as not floor: the cliff top at the cavern's south-east rim (48 to 76 yalms) and five small ledges in the rock wall (about 27 to 34 yalms). They stand 9 yalms or more over the ways and nobody can reach them. The game map draws none of them.",B(212,229,287,272)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, map 56/6 (Periqia), r0

## Trims

- **ground**: the whole map, everything over 2 yalms above the floor taken away: cave roofs, and the lofts in the store chambers. At 3 yalms the lofts stayed, because the store cells under them have a raised floor.
- **lofts**: the same map with the twelve wooden lofts of the six store chambers on. Only the ground under the lofts is left out of its target; the ground trim shows it.

Not floor: the cliff top at the south-east rim (48 to 76 yalms) and five small ledges in the cavern's rock wall (about 27 to 34 yalms).

## Cover

Passes: ground 98.2%, lofts 98.3%, all floor 98.3%. No unseen patch of 20 square map units or more. What stays hidden lies under rocks, under the ends of the two rope bridges and under overhangs.

## Remarks and findings

None in this round.

## Unsure

- Most plateau edges in the cavern get no wall line. I tried waist_yalm 0.5, cliff_run_yalm 2 and reach_yalm 4; none helped, so the defaults stay. See plateau-edges in handoff.json.
- The store cells under the lofts have barred fronts. The data counts their floor as reached; I did not find out whether players can open them.
- The opening to 56/2 at the cavern's north-west is in the data, but not on the game map.
- brief.md finds no water on the game map; the 3D view has pools, and the game map looks slightly grey there.
""")
