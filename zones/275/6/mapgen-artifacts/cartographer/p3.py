s=open('scratch/draw2.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("(1225,951),(1225,1069)]","(1225,951),(1225,1064),(1222,1064),(1222,1069)]")
r("(1207,969),(1207,1069)]","(1207,969),(1207,1064),(1210,1064),(1210,1069)]")
r("H(g,987,1069,1216)","way(g,[(987,1207),(1064,1207),(1064,1210),(1069,1210)],[(987,1225),(1064,1225),(1064,1222),(1069,1222)])")
r("[(1235,1207),(1289,1207)","[(1235,1210),(1240,1210),(1240,1207),(1289,1207)")
r("[(1235,1225),(1271,1225)","[(1235,1222),(1240,1222),(1240,1225),(1271,1225)")
open('scratch/draw2.py','w').write(s)
import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='corridor-width':
        e['text']="Changed in r2 (F003): the corridors are 18 px wide and the round halls full octagons 54 px across, on the edge of the walkable floor, as on the other maps of the zone. In 3D the wall faces stand further in, about 13 px apart in the corridors: the outer strip of the floor lies behind them. That holds for the zone as a whole, if somebody wants to look at it. The openings between halls and corridors are 12 px, the width of the doors, so the short steps there are meant."
        e['for']=["decorator","reviewer"]
    if e['id']=='passages-open':
        e['text']=e['text'].replace('937,768','933,768').replace('768,1001','768,997').replace('1111,768','1115,768')
json.dump(h,open(p,'w'),indent=1)
new=open('out/replies.json','w'); json.dump([{"id":"F003","reply":"fixed","text":"All corridors are 18 px wide now, with their walls on the edge of the walkable floor, and all eleven round halls are full octagons 54 px across. The openings between halls and corridors keep 12 px, and so do the three doors. The passages past the map are 18 px wide too. For the zone: the width was no slip. Seen straight down in 3D at 1088,820 (mg view, height 164, pitch -90, fov 120) the wall faces stand about 13 px apart, on the inner traced lines, and the outer strip of the floor in walkable.geojson lies behind them. I followed the other maps because one zone needs one width (Z-01) and the game map is nearer to it. If the true wall faces are wanted instead, that is a change to all the maps of the zone.","changed":__import__('re').findall(r'<path id="([^"]*)"',open('out/drawing.svg').read())}],new,indent=1); new.close()
r=json.load(open('out/replies.json')); r[0]['changed']=[i for i in r[0]['changed'] if not i.startswith('ledge')]; json.dump(r,open('out/replies.json','w'),indent=1)
p='out/report.md'; t=open(p).read()
t=t.replace("rounds r0 and r1\n","rounds r0 to r2\n\n## Round r2\n- F003, fixed: the corridors are 18 px wide and the round halls full octagons 54 px across, as on the other maps of the zone. Doorways keep 12 px. In 3D the wall faces stand about 13 px apart; if those are wanted, all maps of the zone have to change.\n")
t=t.replace("- Corridors are 12 px wide, not about 18: the walls stand there in 3D.\n","- The doorways between halls and corridors are 12 px wide, their true width. The game map draws them as wide as the corridor.\n")
open(p,'w').write(t)
