import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='rock-steps':
        e['text']="The nine tunnel bends with stair lines are steps in the natural rock: the texture shows ridges across the climb there, and 3D views in the northwest, west and east tunnels show real treads. The game map does not draw them. The sloping floor between the bends has no such ridges and stays plain."
    if e['id']=='drop-arrows':
        e['text']="The red arrows in the two big halls point north, from the high south part down to the low north part, about 4 yalm. The game map does not draw this drop. They stay where they are, as ten-free-columns asks. Neither touches a column: wall-31 and wall-32 are well clear. The nearest is wall-30 at (1101, 1355): about 1 px lies between its line and the head of the east arrow, less than the 2 px of E-09, and the arrow's light border reaches its line. If that is too close, moving the arrow about 4 px west is enough, but that needs an editor's word."
h=[e for e in h if e['id']!='strange-apparatus']
h.append({"id":"strange-apparatus","for":["reviewer"],"applies_to":{"box":[379,1474,706,1534]},"text":"The Strange Apparatus and its name stand on this map on purpose, though 193/14 has the room too (remark strange-apparatus, E-16). The game map prints neither. No key, sack or gate belongs there."})
json.dump(h,open(p,'w'),indent=2)
