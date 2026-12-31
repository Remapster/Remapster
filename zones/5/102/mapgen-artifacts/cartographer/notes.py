import json
D,V,E,S=['decorator'],['decorator','reviewer'],['editor','reviewer'],['surveyor','reviewer']
N=[
('west-storeys',V,'The west cave has tunnels on three storeys, drawn one over another: low (-3 to 31 yalms), middle (29 to 56), high (65 to 107). Tunnels that only cross in the drawing do not join. The layers follow the data: floor-L1 only where a tunnel lies over another, floor-L0 elsewhere. Where two tunnels run along the same line, the lower one has no dashes of its own.',[660,1020,930,1260],1),
('west-low-dead-end',V,'The low tunnel at (752, 1056) goes on north and east to a dead end at (781, 1047), nearly all of it under the high tunnel. The strip that showed beside the high tunnel is left out, as it read as a mistake.',[745,1035,792,1060],0),
('west-middle-end',V,'The middle tunnel from the south ends at (785, 1067), at 52 yalms, over the middle tunnel from west to east at 40 yalms. They do not join.',[776,1062,796,1090],0),
('west-high-south-mouth',V,'The high tunnel opens to the surface at (848, 1183), at 105 yalms, straight over a middle tunnel at 29 yalms. The middle floor has a gap from 1183 to 1194 on purpose, so that the high way can fade out over it. The two do not join.',[838,1176,860,1200],1),
('west-high-west-mouth',V,'The high tunnel opens to the surface at (737, 1072). Its way beyond is only 13 px long, as the middle tunnel at (720, 1072) lies beside it.',[716,1062,745,1082],0),
('exit-z05a',V,'Exit z05a at (864, 1104) is in the low tunnel, under the high one. Its floor is drawn on to (880, 1091), past the exit line, so that the way shows north of the high tunnel. Point the exit label there. Home point 5 is low too.',[845,1060,890,1112],1),
('tunnel-drops',D,'Five steps of about 1.7 yalms cross a tunnel, one way down, seen in the 3D view: ledge-1 at (1360, 699) down to the south, (1061, 1104) down to the west, (1104, 955) down to the south, (1552, 987) down to the south, (1349, 1360) down to the west. Each needs its red arrow, small, as the tunnels are about 8 px wide.',None,0),
('ledge-reach',V,'svgq reach says that exits z052 and z05c are walled off. The ledges across the tunnels do that: people get out over them, and not back in.',[1034,900,1180,1115],1),
('ledge-reach-south',V,'Exit z052 leads into the south cave, whose way out to the surface is a drop at (1349, 1360). So svgq reach calls it walled off, as people get out there and not back in.',[1285,1095,1372,1368],1),
('west-high-loop',V,'At (784, 1045) a wall stands between two high tunnels: the one from the south ends at 66 yalms, under the loop at 84 yalms. They do not join.',[776,1034,794,1056],0),
('surface-exit-z050',V,'Exit z050 to Xarcabard at (784, 1541) is on the surface, on map 5/0. No cave of this map is near it, so nothing is drawn, and its label should not stand on this map.',[770,1525,800,1555],1),
('surface-ground',V,'The ways to 5/0 at (1024, 1041), (1024, 1082), (1024, 1115), (1040, 1024) and (1051, 1024) are ground of the surface over the central cave. Nobody gets there from this map, so it is left out.',[1015,1020,1060,1120],1),
('east-junction',['reviewer','surveyor'],'The middle of the T junction at (1424, 816) is not in this map\'s data. It is drawn from the 3D view of the whole zone, as the way from the south and both arms are one tunnel. If map 5/0 draws it too, take it out there.',[1405,805,1445,835],0),
('north-junction',['reviewer','surveyor'],'The T junction at (1360, 720) is on map 5/0 by the cut. It is drawn from the 3D view, with the start of both arms fading out. The east arm comes out at about (1395, 746). The west arm turns north at 1328, goes over this map\'s tunnel at (1328, 688) and on to about (1313, 656); that part is not drawn.',[1320,695,1402,755],0),
('dead-ends',V,'An unseen wall closes the tunnels at (1040, 629), (1397, 817), (784, 1046) and (875, 1200) in front of a dark hollow with icicles. They end there with a wall. The ends at (752, 1135) and (781, 1047) look alike and are closed the same way, but no unseen wall is in the data there.',None,0),
('shafts',['editor','decorator','reviewer'],'Shafts from the surface come down into the tunnels, among them at (1232, 656), (1424, 816), (752, 1104) and (816, 1168). People may fall in there. Nothing is drawn for them. Should such a place have a marker?',None,0),
('west-doors',V,'Doors _051 to _057 have their foot far above the tunnels they stand over, so there is no gap or room for them. Door _058 at (1028, 1002) lies on the way out of the central cave, which is open.',None,0),
]
o=[]
for i,f,t,b,m in N:
    e={'id':i,'for':f,'text':t}
    if b:e['applies_to']={'box':b}
    if m:e['meant']=True
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Uleguerand Range, map 5/102, round r0

There were no remarks and no findings. The zone has no game map for these caves, so shapes come from the floor data, the pictures and the 3D view.

## What is drawn

- The five caves as natural floor with natural walls, open at the six exits to Bearclaw Pinnacle and at each way to the surface.
- The west cave on three storeys. The upper tunnel covers the lower one. Lower walls are dashed where they cross under it, and left out where both run along the same line.
- Five ledges where a step of about 1.7 yalms crosses a tunnel.
- The heights of the floor colours are set to -15, 45 and 105 yalms, so that the storeys of the west cave differ. The central cave is then all light.

The outlines are new lines made from the floor data, not the traced ones, which have spikes at most bends. So the traced ids are not kept.

## Drawn from the 3D view only

- The junction at (1424, 816), which this map's data lacks.
- The junction at (1360, 720) and the start of its two arms.
- The tunnel ends at (720, 1036), (752, 1135) and (781, 1047).

Their places can be off by a few px.

## Left out on purpose

- Surface ground over the central cave, and exit z050 on the surface.
- The rest of the north cave's west arm, which the cut gives to map 5/0.
- A thin strip of the low tunnel beside the high one at (770, 1048), and three smaller ones.
- 11 px of middle floor at (848, 1188), under the mouth of the high tunnel.

## Unsure

- Whether map 5/0 draws the two junctions as well.
- Whether people fall in through the shafts from the surface, and whether these need markers.
- Whether the crossings in the west cave are clear enough at normal size.
- The colour of the way past exit z05a: the tunnel is low, but it comes out light.

## A command that wrote outside the sandbox

`mg extract view`, run four times, saved four pictures to the surveyor's folder `survey-in/views/`: `low-tunnels-tex-170-248.5-65.png`, `middle-tunnels-tex-170-248.5-65.png`, `high-tunnels-tex-170-248.5-65.png` and `low-tunnels-tex-318.5-170-60.png`. I did not open them, and left them there. Nothing in the drawing comes from them.
''')
