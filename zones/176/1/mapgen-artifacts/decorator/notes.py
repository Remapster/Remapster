import json
f='out/handoff.json'; h=[e for e in json.load(open(f)) if e['id'] not in('floor-short-of-shore-h7','small-water-left-out')]
for e in h:
    if e['id']=='ponds-filled':
        e['text']="Nine ponds are filled with rm-f-pond, as the cartographer's handoffs pond-h7, ponds-south, pond-g5, pond-f6, pond-l11, pond-m10, pond-n14 and plank-chamber-water ask, after remark hollows-with-water, remark ticket-2026-12-31 and W-12. This replaces what F007 and F008 settled about dry pits. The pictures show bare ground there; the floor data has deep water."
        e['applies_to']={'box':[388,632,1800,1828]}
h+=[
{"id":"plank-pond-filled","for":["reviewer","cartographer"],"text":"Remark ticket-2026-12-31: pond.plank-chamber fills the small pool at the south end of the low rock, right up to wall-48 and the cave wall. Its north shore is the cartographer's estimate, and whether the whole low rock is under water is still open. If the shore moves, the fill has to follow it. I cannot see map 176/3 from here, so I have not compared the two pools.","applies_to":{"box":[388,762,420,782]}},
{"id":"plank-pond-edge-heavy","for":["cartographer","reviewer"],"text":"Question: wall-48 is a full wall line, 3 px, while S-04 gives a pond inside the floor a thin edge and the other shores (wall-41 to wall-47) are rm-s-water_edge. On so small a pool the thick line stands out. Is it meant, as nobody gets to this ground?","applies_to":{"feature":"wall-48"}},
{"id":"small-puddles-left-out","for":["reviewer","cartographer"],"text":"The small patches of water beside the pond of N-14 are not filled. They are floor in the drawing, which would hide water, and the cartographer's question small-puddles is open. If they become ponds, I fill them.","applies_to":{"box":[1632,1664,1766,1798]}}]
json.dump(h,open(f,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('## This run'); b=s.index('## On the map')
s=s[:a]+'''## This run, round r0

- **ticket-2026-12-31, done**: it holds. The floor data has deep water at (397, 775), and the cartographer has cut a small pool out of the floor there and taken out the ledge along the planks. The pool is filled with the pond colour, right up to its lines.
- **Pond in H-7**: its west edge now follows the corrected shore by (1038, 947), as the cartographer asked (F012). The fill no longer shows outside the line.
- **central-steps-arrow and east-steps-arrow, done in an earlier run and kept**: no stair lines in the two tunnels, one red arrow in each. Both arrows are about 41 px long, not 45, so that floor stays free on both sides of the head.
- There were no open findings for the decorator. The labels and everything else are unchanged.

'''+s[b:]
s=s.replace('the eight ponds.','nine ponds: C-6, F-6, G-5, H-7, two in J-12, L-11, M-10 and N-14.')
import re
s=re.sub(r'- Water at \(397, 775\).*\n','- Water on the small patches in M-13 to N-14: the drawing has floor there, and the cartographer has asked the editors about them.\n',s)
s=re.sub(r'- \*\*Plank chamber\*\*.*\n','- **Size of the pool in the plank chamber**: the data marks water only at the south end and stops at about y 768. The north shore is the cartographer\'s estimate. Whether all the low rock is under water needs a look in the game.\n- **Map 176/3**: I cannot see it from here, so I have not compared its pool with this one.\n- **Edge of that pool**: it is a thick wall line, while the other shores are thin. I asked the cartographer whether that is meant.\n',s)
open(p,'w').write(s)
