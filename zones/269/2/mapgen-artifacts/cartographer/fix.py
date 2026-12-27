s=open('scratch/draw_r1.py').read()
s=s.replace("t=open('drawing.svg').read()","t=open('scratch/drawing.r0.svg').read()\na=t.index('<g id=\"moh-gates\"')\nt=t[:a]+t[t.index('</g>',a)+4:].lstrip()")
open('scratch/draw_r1.py','w').write(s)
import json
json.dump([{"id":"F001","reply":"fixed","text":"The three lava pools are now pits: one closed rm-s-wall with data-pit=\"1\" each, their floor taken out of floor-1. The north and east ones keep the lobe behind the cave wall, and wall-t6195e meets them on both sides. The south one is the traced line wall-t900d2, brought back. One reason given does not hold: walkable.geojson has no gap at the pools. It has level 0 floor in all three (the brief gives about -60.5 for them), but not in the two lobes, and its reach search was off, so it does not tell whether players get there. I drew them as pits to match 269/1 and the red of the game map. If people do walk on the lava, W-12 would not fit, on 269/1 either.","changed":["floor-1","wall-tfdfd6","wall-t931ca","wall-t900d2"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("cartographer, round r0\n\nThere were no remarks and no findings.","cartographer, round r1\n\n## Finding F001\nThe three lava pools are drawn as pits now, as on 269/1. The north and east ones keep the lobe behind the cave wall. Nothing else changed.")
r=r.replace("rooms, bridges or pits: the brief lists none","rooms or bridges: the brief lists none")
L=[]
for l in r.split("\n"):
    if l.startswith("- The three lava pools:") or l.startswith("- The alcoves have no"): continue
    if l.startswith("- The two lava alcoves"): l="- The cave wall has no line where the north and east pits run on under it: the game map draws the lava without a break there."
    if l.startswith("- Whether people can walk"): l="- Whether people can walk on the lava. The data has floor in the three pools, at about -60.5, but not in the lobes, and does not tell whether players get there. The pits say that nobody can."
    if "The one of 3.8 yalm" in l: l=l.replace("north alcove","north lava lobe")
    L.append(l)
open('out/report.md','w').write("\n".join(L))
