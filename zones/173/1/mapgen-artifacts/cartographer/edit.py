import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
A='M524,1109 L532,1109 L538,1106 L543,1109 L544,1113 L539,1118 L533,1122 L528,1123 L524,1118 Z'
B='M557,1141 L570,1142 L571,1149 L562,1157 L557,1163 L550,1164 L546,1159 L544,1153 L551,1147 Z'
r(' data-pit="1"','',2)
r('data-name="West pits"','data-name="West ponds"')
r('L741,1305 L734,1303 L735,1293 Z"/>\n</g>\n<g id="bridges"','L741,1305 L734,1303 L735,1293 Z '+A+' '+B+'"/>\n</g>\n<g id="bridges"')
r('L704,1134 L688,1130 L676,1138"/>\n','L704,1134 L688,1130 L676,1138"/>\n'
 f'<path id="wall-12" data-layer="walls" class="rm-s-wall" d="{A}"/>\n<path id="wall-13" data-layer="walls" class="rm-s-wall" d="{B}"/>\n')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='west-pits':
        x['id']='west-ponds'
        x['text']=("Two ponds in the cavern floor with a natural rock bridge between them (remark hollows-with-water; style guide W-12, S-03). "
         "ledge-2 (north) and ledge-3 (south) are their edges: closed lines with no mark and no floor inside, so compose fills nothing there. "
         "Decorator: fill each with the pond colour, rm-f-pond, right up to its line; no pit fill and no red arrow. "
         "This takes back the older handoff west-pits, which called them pits that compose fills and a closed gully with no way on, and told you to take out your own fills: they are not dry. "
         "The surveyor's west-pits-rims holds for the rims only. The 3D view does not show this water; the floor data has deep water there and it was seen in the game. "
         "Both open into the cavern wall, so the pond's line is the wall there, and wall-te35af, wall-10, wall-tf4e81 and wall-11 end on it.")
    if x['id']=='left-out-rocks':
        x['text']=("Flat boulder plates 1 to 1.5 yalms high on the low cavern floor, and the rock pillars along the ledge edges, have no line on purpose: the game's map leaves them out. "
         "So have two stubs of rock, 10 px from tip to tip and under 6 square yalms each, at (525, 1248) and (1165, 1120), and smaller ones beside them: "
         "they are at the lower limit of W-08. The two large free rocks have outlines, see hall-rocks. Add no rock stencils for any of these.")
h.append({"applies_to":{"box":[522,1104,573,1166]},"for":["decorator","reviewer"],"id":"hall-rocks",
 "text":"wall-12 and wall-13 are the closed outlines of the two free-standing rocks in the hall (F010, W-08), with bare paper inside. Decorator: take out outcrop-1 and outcrop-2, which stand on them, and put nothing in their place. They are rock, no holes and no ponds."})
json.dump(h,open(p,'w'),indent=1)
