import json
f='out/drawing.svg'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('L1120,576 L1123,602','L1120,579 M1123,598 L1123,602')
r('L1184,576 L1187,602','L1184,579 M1187,598 L1187,602')
r('<g id="blacktea-river" data-name="Blacktea River">\n','''<g id="blacktea-river" data-name="Blacktea River">
<path id="floor-upper-bridge" class="rm-f-floor_built" data-layer="floor-L1" d="M1114,579 L1190,579 L1190,598 L1114,598 Z"/>
<path id="wall-t41994" class="rm-s-wall_built" data-layer="walls" d="M1114,579 L1190,579"/>
<path id="wall-tfbb49" class="rm-s-wall_built" data-layer="walls" d="M1190,598 L1114,598"/>
''')
open(f,'w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='river':
        x['text']="Blacktea River runs between the two bank lines down to the street bridge at y 758 to 778, and under the upper bridge at y 579 to 598. The line at y 633 is the waterfall's brink, a drop of about 9 yalm."
h.insert([x['id'] for x in h].index('river')+1,{"id":"upper-river-bridge","text":"Note upper-river-bridge: the upper bridge (x 1114 to 1190, y 579 to 598) is drawn as the game's map draws it: a plain bar with two side lines, open at both ends, the river above and below it. It is floor-L1, so water drawn through there passes under it. It has no walkable floor in the data and nobody reaches it: an island in the reach check is right here. The land at its ends is land colour, not water. The bank lines stop at its edges on purpose, with no dashed line under it, as on the game's map. It lies about 3 px further north than there, at the model's place.","applies_to":{"box":[1112,576,1192,604]}})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
n=open('out/notes.md').read()
a="- The bar across the river near y 590 on the game's map is not in the data and not drawn.\n"
assert a in n
n=n.replace(a,'').rstrip()+"""

## Round 3
- **upper-river-bridge**: done. The bridge is a plain bar from bank to bank at the model's place, with a line on each side and open ends. The river's bank lines stop at its edges, as on the game's map, so nothing dashed runs under it.
- The third warehouse's retraced line (now wall-tf77cc) is the same wall: the drawing keeps wall-taea34 as it was. The other new traced lines are already covered by the drawn cliff (wall-t1abaf) or are small ship parts (wall-tb49bb, wall-ta5e4f) and are not drawn.
"""
open('out/notes.md','w').write(n)
