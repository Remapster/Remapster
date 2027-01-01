p='out/drawing.svg'; s=open(p).read()
a='L1037,1138 Z"/>\n'
i=s.index('id="floor-14"'); j=s.index(a,i); assert j-i<500
s=s[:j]+'L1037,1138 Z M1037,1014 L1037,1034 L1119,1034 L1119,1014 Z"/>\n'+s[j+len(a):]
m='<path id="wall-t282d0"'; k=s.index(m)
s=s[:k]+'<path id="wall-27" class="rm-s-wall_built" data-layer="walls" d="M1037,1014 L1119,1014 L1119,1034 L1037,1034 Z"/>\n'+s[k:]
open(p,'w').write(s)
import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
  if e['id']=='cannon':
    e['for']=['decorator','reviewer']
    e['applies_to']={'box':[1036,1005,1134,1043]}
    e['text']=("Corrected: the floor does not run on under the great cannon. In 3D there is an open channel with brick sides, (1037,1014) to (1119,1034), about 6.4 yalms deep, and the brief lists it under \"Hollows with water\" (deep, H-8). By W-12 and S-03 its edge is now wall-27, one closed line without a mark, and floor-14 is open there. Decorator: fill it with rm-f-pond, and fit your landmark (about (1037,1007) to (1132,1041)) to wall-27, so that no second line runs close beside it. Still yours: the pointed end at 16 yalms, (1118,1024) to (1133,1024), the brick block in the middle, about (1069,1021) to (1081,1027), and the two at its sides. The 3D view shows bare paving at the bottom; it never shows this kind of water.")
  if e['id']=='stairs':
    e['text']+=" At the two flights up to the deck at 17 the step beside the stairs now has its wall on x 1342 (wall-23 to wall-26, remarks deck-step-north and deck-step-south). The stairs are open between y 910 and 933, and between y 1115 and 1138. Their side walls, from x 1318 to 1342 at those four heights, are not in the drawing: if you draw them with the stairs, end them on these pieces."
h.append({"id":"deck-step","for":["decorator","reviewer"],"text":"The four short walls on x 1342 (wall-23 to wall-26) stand on purpose: the deck steps from 14 to 17 yalms there. lint calls two of them stubs and two loose ends; their free ends are the sides of the stairs (remarks deck-step-north and deck-step-south).","applies_to":{"box":[1338,900,1346,1148]}})
h.append({"id":"channel-water","for":["editor","reviewer"],"text":"At H-8, (1059,1023), the data has deep water in the channel of the great cannon, and the map now treats it as a pond by W-12. No remark of this map speaks of it. Is there water in the game? If it is dry, it is a pit: put data-pit=\"1\" on wall-27 and leave out the green.","applies_to":{"box":[1036,1012,1121,1036]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
