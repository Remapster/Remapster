import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both remarks of 2026-12-30 are followed: the chasm narrows to one point at each end, and the short ledge in F-8 joins the two rocks. Its bridges and ledge ways are open, and the mazes, the gas marks, Parradamo Tor, the exits and the names read well. There is no new finding."
d['remarks']={"cartographer:chasm-ends-narrow":"followed: wall-t4a758 ends in one point at (799,750) and wall-ta571c at (976,1243); both outlines are closed, keep their pit mark and are filled up to the line",
"cartographer:west-plain-step":"followed: ledge-5 runs by the four points of the remark from wall-639 to wall-636 and ends there; it shows over the dark ground, and the ground south of the small rock is open"}
d['coverage']['G-8']="the chasm runs on without a break round both bends; mountains clear of it"
d['coverage']['H-8']="bridge (976,1004) is open; ledge-4 has its red arrow, pointing down; the chasm's bend is clean"
d['coverage']['H-9']="bridges (1012,1136) and (1012,1200) open; ledge-2 and ledge-3 stand at drops of about 20 yalm, where stops.geojson has unseen walls and no drop, so they need no arrow"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 7/0 (Attohwa Chasm)

All 35 cells looked at. Both remarks of the ticket are followed, and there is no new finding.

- **chasm-ends-narrow**: the chasm narrows to one point at (799,750) in F-6 and at (976,1243) in H-10. Both outlines are closed and filled.
- **west-plain-step**: ledge-5 joins the long rock to the small one, from (755,1027) to (756,1035), and ends there. South of the small rock the ground is open.
- **Nothing else of the chasm changed?** This folder has no drawing from before the run, so I could not compare. The bridges, ledge ways and bends look right against the data.
- **The checks**: labels are clear. The doors flagged are the miasmas, open and unmarked as the remark miasmas asks. The islands and slivers are the Tor's narrow ledges. Exit z074 ends in a one-way drop with its red arrow. decor-check lists the dark ground and the gas marks on the walls: both lie so on purpose.
- **The leaders**: that of Parradamo Tor crosses two hills and the cliffs, as it must to reach the top. That of Kabhukka's Claws ends in a hill, as on the game map.

## Routes

- Exit z072 to the west plain: G-7, G-6 over the bridge at (852,816), F-6. Clear; the chasm's new point stands well off the covered way.
- West plain north to south: F-6, E-7, E-8, F-9, F-10. The maze reads well, the gas marks read as blocked.
- Across the step in F-8: from the west one sees a closed line from rock to rock, and the way round the south of the small rock. Clear.
- West plain to the east plain: F-7, G-7, H-8 over the bridge at (976,1004), H-9 over (1012,1136), then I-8. Clear.
- Exit z074 to the east plain: H-7, H-8 down the drop, I-8. The red arrow says it is one way.
- Exit z070 to both plains: G-10, G-9 to the west plain; H-9 over the bridge at (1012,1200), H-10 to the east plain. Clear; the chasm's new point ends between the two covered ways and touches neither.
- Round the foot of Parradamo Tor: J-8, K-8, K-9, J-9. Closed at (1371,1055) and (1282,1178), where the heights show rock.
- From the ground to the lowest ledge: K-9 at (1371,1097) and (1367,1107), both open.

Cleared up: the short lines on the ledge ways at (861,871), (1002,1160) and (1020,1159) need no red arrow by the data. stops.geojson has unseen walls along the ends of the upper ledges there, and no drop.

## Unsure

- **The small rock in F-8**, wall-636, is drawn from y 1035 to 1049. The remark west-plain-step says that people walk up and down at y 1041 to 1056. Both hold only if they walk beside the rock. The remark keeps the rock as it is, so I raised nothing.
- **The way at (1380,1052)**, east of the Tor: the hill wall-t0fa01 closes it. It is a low saddle in the data, about as steep as the boulder chain at (1470,1124), which the test in the game found closed. Somebody in the game could try it.
- **The way up the Tor** above the lowest ledge comes from the heights only.
- **Where a ledge touches the ground** at (1257,1139), (1325,1175) and (1335,1179) there is no line. Whether people can walk up there is not tested.
""")
print(len(d['coverage']),d['new'],d['changes'])
