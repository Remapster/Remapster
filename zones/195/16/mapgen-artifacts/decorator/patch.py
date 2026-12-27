import re,json
p='scratch/draw.py';s=open(p).read()
s=re.sub(r"^A=.*$","A=[('southwest',815,1180,-57),('main',1295,864,-115),('main',1440,911,-27),('main',1248,1265,155),('main',1424,1503,-114)]",s,flags=re.M)
s=s.replace("""n=max(1,round((b-a)/5)); st=(b-a)/n
    ts=[round(a+st*(k+.5)) for k in range(n)]""","""st=5 if b-a>8 else 4; n=max(2,(b-a)//st); o=round((a+b-(n-1)*st)/2)
    ts=[o+st*k for k in range(n)]""")
s=s.replace("('northwest','y',486,509,410,422)","('northwest','x',514,520,474,486),('northwest','y',486,509,410,422)")
open(p,'w').write(s)
exec(open(p).read())
j=json.load(open('out/labels.json'))
N={'z5f2':((772,478),None),'z5f0':((453,1129),'arrow below it, as there'),'z5f4':((844,881),'arrow below it, as there'),'z5fa':((772,1320),None),'z5f6':((1742,676),'moved up a little, clear of the grid line'),'z5f8':((1098,1066),'moved right, nearer to its arrow, and clear of the grid line')}
for l in j['labels']:
    k=l['id'].split(':')[1];(x,y),t=N[k]
    l['note']=f'gamemap: printed at ({x}, {y})'+(f'; {t}' if t else '')
    if k=='z5fa': l['label']['offset']=[34,136]
    if k=='z5f6': l['label']['offset']=[-18,-136]
json.dump(j,open('out/labels.json','w'),indent=2)
json.dump([
{"id":"stairs-measured","for":["reviewer"],"text":"Stairs in the built corridors come from the heights and the 3D view: real treads, about 0.4 yalm each, with flat landings between the flights. The game map does not show them. The steps are 1.6 px apart, so a line stands for about three. They stop at the exits, short of the way past.","applies_to":{"box":[380,470,560,640]}},
{"id":"arrows-in-tunnels","for":["reviewer"],"text":"The red arrows of the five drops have the stencil's own size in tunnels 12 px wide. Each is turned and set on its ledge so that the tail stays in the tunnel and the head in the cave without crossing a wall; angles and points differ a little from those in the brief.","applies_to":{"box":[1222,838,1464,1514]}},
{"id":"chambers-left-plain","for":["reviewer"],"text":"The stone coffins and the low stepped platforms in the chambers are not drawn: the game map leaves them out, and at 3 to 6 px they would only be blots.","applies_to":{"box":[1608,1224,1784,1400]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 195/16, round r0

No remarks and no findings were open.

- Labels: the six exits to Batallia Downs, the only names on the game map, stand where it prints them or close by. Each arrow starts where the drawn way ends.
- Stairs: drawn in the sloping built corridors, measured on the heights and checked in 3D at two of them. The four short flights round the middle chamber have two lines each.
- One-way drops: five red arrows, one on each ledge the cartographer named.
- Water, gold buildings, woods: the game map has none, so none are drawn.

Unsure of:

- Coffins and the low platforms in the chambers are left out, as on the game map. They are 3 to 6 px large.
- The small framed squares near some cave ends are not drawn. What they are is not known.
- The five arrows are large beside the narrow tunnels.
""")
