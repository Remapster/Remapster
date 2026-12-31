import json
p='out/handoff.json'; h=json.load(open(p))
i=[k for k,e in enumerate(h) if e['id']=='open-mouth'][0]
h[i]={"id":"tunnel-end-closed","for":["decorator","reviewer"],"applies_to":{"box":[1116,720,1172,752]},
"text":"The short tunnel west of the chamber at (1184, 736) ends at x = 1152 with a wall on purpose: the closing piece of wall-1, from (1152, 730) to (1152, 742). The remark i6-tunnel-ends asks for it, as the way leads nowhere in the game. floor-2, the piece past the end, is taken out for the same remark, though this run's message lists it as changed on master. This replaces the entry open-mouth and what F007 and F009 asked for. No name, no arrow and no sign here."}
h.append({"id":"exit-mahogany-door","for":["reviewer","editor"],"applies_to":{"box":[1120,664,1148,684]},
"text":"The brief lists an exit to 65/1, 'Mahogany Door', at (1127, 678), set by hand and not exact. The nearest floor is the dead end at (1140, 672), which the drawing keeps closed, as the data shows rock there. If the door is at that dead end, its wall needs an opening. An editor would have to say; F005 is about the same point."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
a=s.index('**This round**'); b=s.index('**Earlier rounds**')
s=s[:a]+'''**This round**
- i6-tunnel-ends, done: the short tunnel west of the chamber behind the door at (1184, 704) is closed at x = 1152 by a natural wall from y 730 to 742, a part of wall-1. floor-2, the piece past the end, is taken out. The door and the rest of the floor are as they were.
- floor-2 was changed on master since the last run, and the message of this run asks to keep such changes. The remark names floor-2 and asks to take it out, so the remark was followed. Nothing else changed in the drawing.

'''+s[b:]
s=s.replace('round r2\n','round r0 of the regeneration run\n',1)
s=s.replace('- F009, fixed','- F009, fixed') 
s=s.replace('**Earlier rounds**\n- F007, fixed: a short piece in `context` goes on past the open tunnel mouth and fades out.\n','**Earlier rounds**\n- F007 and F009, fixed then: a short piece past the tunnel mouth, with dashed sides. The remark i6-tunnel-ends now takes their place.\n')
s=s.replace('There is no feedback.\n\n','')
import re
s,n=re.subn(r'- Where the open tunnel mouth at \(1152, 736\) leads\..*\n','- Where the exit to 65/1, "Mahogany Door", is. The brief has it at (1127, 678), set by hand and not exact, off the floor. The dead end nearest to it, at (1140, 672), stays closed.\n',s); assert n==1
open('out/report.md','w').write(s)
