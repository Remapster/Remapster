import json
s=open('scratch/labels.py').read()
s=s.replace("((1134,1122),(985,1232),(925,1258))","((1133,1121),(964,1192),(935,1240))").replace("[1302,738]","[1305,738]")
open('scratch/labels.py','w').write(s)
t=open('scratch/build.py').read(); t=t.replace("540,640 575,690 605,730","540,640 575,685")
open('scratch/build.py','w').write(t)
R=[{"id":"F003","reply":"fixed","text":"Added exit-arrow.z1pi, from (507, 938) beside the open end of floor-67 down to the name, clear of the dashes and of the arrow of z1pk. A line of the volcano that ran there is shorter.","changed":["exit-arrow.z1pi","volcano.vozold.lines"]},
{"id":"F010","reply":"fixed","text":"Seven plain round outlines, 9 px across, paper inside, at the points you gave; the texture shows a round block at each. The arrow of z1p4 would have crossed the one at (1089, 1153), so it now runs north of it and is shorter.","changed":["hut-1","hut-2","hut-3","hut-4","hut-5","hut-6","hut-7","exit.zone_line:z1p4"]},
{"id":"F001","reply":"partly","text":"Nothing fits within 100 px of (1135, 755). I tried Alzadaal Undersea Ruins in three lines near its arrow: the best place leaves about 1 px between Ruins and the rock outlines at (1010, 820) and (1105, 825), and the grid line y=704 cuts the first line. In two lines it fills the room as far as x 1243. I moved it 16 px toward its arrow and Halvung 21 px west, to (1305, 738), 171 px from the printed place.","changed":["region.halvung","exit.zone_line:z1pm"]},
{"id":"F004","reply":"refused","text":"The N still touches the dashed chamber. I tested every whole px from x 440 to 659 and y 974 to 999, with the lines centred and aligned left and right: in each, one of the three lines touches the chamber, the coast or wall-87. To clear the chamber the N must go about 14 px right or 9 px down; Execution has about 4 px to the coast, and Chamber about 2 px to wall-87. The end of a volcano line that also reached the N is gone. Only another place for the name would solve it, and in the strait it reads as one name with the Halvung of z1p6.","changed":["volcano.vozold.outline"]}]
json.dump(R,open('out/replies.json','w'),indent=2)
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='exit-names': h['text']+=' For the same reason the N of Navukgo touches the dashed chamber of the tunnel.'
    if h['id']=='shared-halvung-arrow': h.update(id='shared-exit-arrows',text='z1pe and z1pg share one label, and so do z1pi and z1pk. A label holds one arrow only, so the second ones are shapes in decor.svg: exit-arrow.z1pg and exit-arrow.z1pi.')
json.dump(H,open('out/handoff.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo remarks and no findings were open.","rounds r0 and r1\n\n## Round r1\n\n- F003, fixed: the lower tunnel to Navukgo Execution Chamber has its own arrow.\n- F010, fixed: the seven round stone huts are drawn as plain outlines.\n- F001, partly: the area name Halvung moved 21 px west. There is no room within 100 px of its printed place.\n- F004, refused: no place on the island clears the N of the dashes without another line touching the coast or a wall.\n- The way past z1pe now ends inside the island, so its arrow starts at the new end.")
r=r.replace("about 190 px east","about 170 px east").replace("about 185 px, across","about 180 px, across").replace("**The second arrow to Halvung on Vozold (z1pg)** is a shape in `decor.svg`, as a label holds one arrow.","**The second arrows of the two shared names on Vozold (z1pg, z1pi)** are shapes in `decor.svg`, as a label holds one arrow.")
open('out/report.md','w').write(r)
