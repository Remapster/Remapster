import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The west chamber now has a ledge along the drop of each of its four shelves, and the ways through it stay open. The ledge and red arrow at H-7 are still in place. No new finding; nothing is open."
d['new']=[]; d['remarks']={}
d['changes']=[{"id":"F004","status":"fixed","why":"ledge-9 to ledge-13 follow the drops of the four shelves on the height map and join the wall where the drop runs into it. I measured each open end: the ground slopes there without a sheer edge (about 40 to 50 degrees at the steepest). The two banks left without a line are narrow and stepped, each step about 2 yalm, as W-05 allows. Passage, both corners and the tunnel east are open. No duplicate of F002: that one is about the nine sunken pits in the tunnels, this one about raised shelves in a chamber that has no pit; only its box overlaps."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('## Routes')
s="""# Review r1 of map 205/1 (regeneration ticket)

No new finding, and none is open. F004 is fixed: the four shelves of the west chamber have their ledges (F-8, F-9, G-8, G-9). The ledge and the red arrow at H-7 are still there. The 11 cells asked for were looked at.

"""+s[a:]
s=s.replace("Open. Raised: the west chamber looks flat, but shelves stand about 3.6 yalm over its floor.","Open. The west chamber was walked again in r1: its shelves now show as raised ground at the walls, and the way through the middle is clear.")
i=s.index('- **The shelves of the west chamber.**'); j=s.index('- **The nine pits.**')
s=s[:i]+"- **The ledges of the west chamber.** Their free ends lie at slopes of about 40 to 50 degrees, near the limit people can climb. The height map shows them smooth, so the ledges stay open there and have no red arrow. Nobody has tried them in the game.\n"+s[j:]
open(p,'w').write(s)
