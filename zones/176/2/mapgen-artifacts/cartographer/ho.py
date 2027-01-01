import json,re
t=open('out/drawing.svg').read()
pts=lambda i:re.search(r'id="%s"[^>]* d="([^"]+)"'%i,t).group(1).replace('M','').replace(' L',' ')
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='dark-beds-are-floor']
DR=["decorator","reviewer"]
w=lambda a,b:'; '.join(f'wall-{i}: {pts("wall-%d"%i)}' for i in range(a,b+1))
h.insert(1,{"id":"ponds-cut-out","for":DR,"text":"By the remark ticket-2026-12-31 four ponds are cut out of the floor, for the decorator to fill with rm-f-pond: the northern chamber (H-3), and the foot of the drops at G-5, H-8 and I-11. Until they are filled the preview shows bare paper there. Their shores are already drawn, as lighter lines (rm-s-water_edge with data-landing), so they need no second edge from the decorator. The fill has to follow these points. This replaces the older handoff dark-beds-are-floor."})
for n,(id,a,b,box,x) in enumerate([("pond-north",31,33,[984,320,1086,492]," Between these three lines the water reaches the chamber's wall, wall-t73c4f."),("pond-g5",34,36,[845,580,922,668]," wall-34 and wall-35 together close the ring; wall-36 is an islet of floor."),("pond-h8",37,39,[1003,972,1083,1043]," wall-37 and wall-38 together close the ring; wall-39 is an islet of floor."),("pond-i11",40,43,[1093,1389,1173,1460]," wall-40 and wall-41 together close the ring; wall-42 and wall-43 are islets of floor. wall-43 is a round mound, about half a yalm high, at (1150,1434), radius 6.")]):
    h.insert(2+n,{"id":id,"for":DR,"meant":True,"applies_to":{"box":box},"text":"Shore of the pond. "+w(a,b)+"."+x+" svgq reach counts the shore as a wall and calls the floor behind it an island. It is none: people wade through, or it is the rock face under the ledge."})
h.insert(6,{"id":"rock-face-strip","for":DR,"text":"Between each of the three ledges and its pond a strip of floor colour stays, about 8 to 15 px wide: the steep rock face seen from above. The water begins at its foot, as in the data. The red arrows stay; by the remark 0.65 of their size."})
for e in h:
    if e['id']=='pedestals': e['text']=e['text'].replace("plain floor lies there, for the decorator's circles.","the decorator's circles stand for them. They now stand in the pond, which has no islets of floor under them: their paper fill has to lie over the water. Only (1068,398) is on the bank, and (1058,399) is at the shore.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Report, map 176/2, round r0 of the regeneration for the ponds

## This round
- ticket-2026-12-31: my part is done. Four ponds are cut out of the floor, along the water's edge in the floor data: the northern chamber (H-3), and the foot of the drops at G-5, H-8 and I-11. Their shores are lighter lines, as people wade in. No wall crosses a way.
- The three ponds at the drops are about 190, 190 and 175 square yalms, as in the brief. The one in the northern chamber is about 860, where the brief has 667: the mounds stand in it without islets of their own, and bank strips up to about 8 px wide along its west and south-east wall are left out.
- Small dry patches of about 10 square yalms in the three ponds at the drops stay as islets, as the data has floor there.
- The handoff dark-beds-are-floor is taken out. New ones give the decorator the points of each shore.
- drop-to-map-1-ledge: done in the last run, unchanged.

## As before
- All walls as natural rock, floor as natural ground. The ledges, the crossing of the two tunnels and the opening of door _4w6 are unchanged.
- The parts the game map leaves out are drawn: northern chamber, northern hall, lower way, west tunnel.
- wall-t03735 and wall-tff68e are left out on purpose. The mounds of the northern chamber have no outline (F003).
- The six drops the check lists are 1.0 to 1.3 yalm high and at most 2.3 yalm long, at the mounds and round the pool. They have no line on purpose.

## Unsure
- Between each ledge and its pond a strip of floor colour shows the rock face. I kept it because the data's water begins at the foot. I cannot see how 176/3 draws this; if its pond reaches the ledge, the two maps differ.
- The islets are small. If they read as clutter once the ponds are filled, they can go.
- The pool at G-7 keeps its shape; its edge is the decorator's, as before.
''')
