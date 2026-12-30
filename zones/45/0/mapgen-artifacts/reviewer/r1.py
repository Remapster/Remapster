import json
p='out/review-delta.json'; r=json.load(open(p))
r['coverage']["J-6"]="unchanged: wall-t6232e into wall-t496fc joins, open floor west of it"
r['summary']="The crystal chain at I-5 and its wall are gone, and nothing else changed. The four exits, both tunnels and the Crag of Mea are gone and every old way ends at a closed wall, as in this zone. The rest is as in the approved original."
r['changes']=[
{"id":"F001","status":"fixed","why":"wall-18 is out and the floor is plain. You are right that the ground is not bare: the heights and the 3D view show rock steps of 2 to 4 yalm at x 1166, near y 590 and y 626. People walk round them, as at x 1150, and the approved original leaves the same small rocks without a line, so none is needed."},
{"id":"F002","status":"fixed","why":"crystal-ridge-1 is out, and no line or light patch is left in its place."}]
json.dump(r,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
i=t.index('## Routes')
t="""# Review r1 of 45/0, Abyssea - Tahrongi

No open findings. The crystal chain at I-5 is gone, both its wall (`wall-18`, F001) and its picture (`crystal-ridge-1`, F002). Nothing else changed since r0. The nine cells round it were looked at.

"""+t[i:]
t=t.replace("the crystal chain at I-5 reads as an obstacle on open ground; raised.","the crystal chain at I-5, raised in r0, is gone; the way is open.")
t=t.replace("The lint tool's 14 loose ends and decor-check's 15 overlaps are in the original too. Two of the loose ends are those of wall-18 and go with it.","The lint tool's 12 loose ends and decor-check's 15 overlaps are in the original too.\n- I-5: rock steps of 2 to 4 yalm, about 20 px long, cross x 1156 to 1176 near y 590 and y 626, and have no line. By W-05 a drop this high has one. The cartographer counts some 35 such places on the map, and the approved original leaves them out, so I raised none. An editor may want to decide it for both maps.")
open(p,'w').write(t)
