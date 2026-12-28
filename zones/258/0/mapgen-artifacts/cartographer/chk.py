import re,json
from shapely.geometry import box,LineString
s=open('out/drawing.svg').read()
for r in json.load(open('cartographer.feedback.json'))['remarks']:
    if 'applies_to' in r:
        b=box(*r['applies_to']['box']); h=[]
        for i,d in re.findall(r'id="([^"]+)" class[^>]* d="([^"]+)"',s):
            for q in re.findall('M[^M]+',d):
                c=[tuple(map(int,t.split(','))) for t in re.findall(r'-?\d+,-?\d+',q)]
                if 'Z' in q:c.append(c[0])
                g=LineString(c).intersection(b)
                if not g.is_empty:h.append((i,g.wkt[:60]))
        print(r['id'],h)
hd=json.load(open('out/handoff.json'))
drop={'east-border','arena','arena-gallery','lone-hall','gilded-chamber','storage-chamber','drawbridges','exit-labels','channels','crossings','closed-door-room'}
hd=[e for e in hd if e['id'] not in drop]
A=["decorator","reviewer"]
def add(i,t,f=A,box=None,meant=False):
    e={"id":i,"for":f,"text":t}
    if box:e["applies_to"]={"box":box}
    if meant:e["meant"]=True
    hd.append(e)
add("only-game-map-halls","Only the halls, rooms and tunnels of the game map are drawn, by the remark only-the-game-maps-halls and its boxes. Texture, heights and walkable floor show many more; they are left out on purpose, with walls and channels. Put no water, landmark or label for them.")
add("closed-gates","Sixteen tunnels end at a gate, where the game map draws a bar: at 440,620; 632,684; 632,940; 632,1196; 824,748; 824,876; 1208,748; 1208,876; 1592,620; 1400,684; 1400,940; 1400,1196; 1784,812; 1784,1196; 1848,620; 1848,1004. One wall line closes walk and channels there. In the data these are drawbridges and the way goes on. svgq doors reports 'wall through'; that is meant.")
add("open-gates","The gates at 440,1004, 632,812, 1400,812, 1592,1004 and 1784,1068 lie between halls that both stay. The walk runs through them, 8 px wide, over the raised bridge. The game map draws a bar across three of them (440,1004; 632,812; 1784,1068); I left the way open, as people walk through.")
add("crossings","At 1784,620 and 1784,1004 the west-east walk is a bridge over the north-south one. They do not meet, though the game map draws a plain cross. The lower way ends in a wall at y 584 and 654 in N-5, and at y 970 in N-8, where the game map closes it. In N-5 only this short piece of it is left, so nothing on this map leads to it.",box=[1756,580,1812,1036],meant=True)
add("channels","The paper-coloured ground between the walk's edges and the outer wall of each block is the bottom of the channels, 5 to 11 yalm below the walks. The game map colours it green, so it is meant for water, up to both lines, also in the short pieces before the closed gates and in the small corners between a bent walk and its hall. The bare paper outside the blocks is no channel. I drew no floor there.")
add("dead-ends","These short ways end in a wall in the data and on the game map: 343,748; 704,1424; 1688,748; 1752,1324. The chambers behind the first and the last are left out.")
add("closed-door-room","In the room at 1628-1690, 720-776 a gatehouse with a shut double door stands on the line x 1660, with railings beside it. Nobody gets past. I kept the plain room with its stub, as on the game map.",box=[1628,720,1690,776])
add("exit-labels","In their starting places three exit labels lie over drawn halls: Western Adoulin at C-5 and at I-6, and Eastern Adoulin at M-10. The game map has them on empty ground beside the arrows.",["decorator"])
json.dump(hd,open('out/handoff.json','w'),indent=2)
