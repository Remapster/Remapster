import json,re
p='out/decor.svg'; s=open(p).read()
G={'gate.rolanberry':(1422,1428,546),'gate.grauberg-west':(846,852,1407),'gate.grauberg-east':(1069,1075,1436),'gate.beadeaux':(1453,1459,1339)}
ids=[]
for g,(a,b,y) in G.items():
    r=lambda t:f'M{a},{t:g} L{b},{t:g} L{b},{t+1.5:g} L{a},{t+1.5:g} Z'
    i=g+'-shut'; ids.append(i); assert i not in s
    m=re.search(r'<path id="%s" [^>]*/>\n'%re.escape(g),s)
    s=s[:m.end()]+f'<path id="{i}" data-layer="decorations" class="rm-f-ink" d="{r(y-2.75)} {r(y+1.25)}"/>\n'+s[m.end():]
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='gates-drawn':
        e['text']=("The four gates are landmarks: two paper blocks each. The game map draws none; they are new in the data and stand shut across the ways to the exits. Two thin ink lines close each gap (R-03, F003), plain between them, as the ticket says that a player opens these gates by examining them. The gap is drawn 6 px wide, a little wider than the door (4 px). Each pair lies within 1 px of its door's y, so that no line sticks out past the blocks. Blocks and lines lie over walls and floor on purpose, as the gates run on over the banks, so decor-check names the blocks. The round towers beside the gates at I-11 and L-11 are left out as small.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"Each of the four gates now has two closed rm-f-ink lines across its gap, 1.5 px thick with 2.5 px between them, from the inner edge of one block to that of the other, plain between. 3D views show a grille in _2i0 and a spiked leaf from side to side in the other three. The pair is centred on y 546 at gate.rolanberry, 1339 at gate.beadeaux and 1407 at gate.grauberg-west, each 1 px from its door so that no line sticks out past the blocks, and on the door's own y 1436 at gate.grauberg-east. Blocks, walls and floor are as they were.","changed":ids}],open('out/replies.json','w'),indent=2)
