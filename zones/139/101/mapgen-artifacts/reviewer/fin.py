import json,re,subprocess
t=open('drawing.svg').read()
d=re.search(r'id="floor-1".*?d="([^"]+)"',t).group(1)
P=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
def ins(x,y):
    c=False
    for (a,b),(e,f) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
    return c
o=subprocess.run(['./mgpy','measure.py','drops','0','0','2048','2048','--trim','all','--drawing'],capture_output=True,text=True).stdout
n=0
for l in o.splitlines():
    m=re.findall(r'\((\d+), (\d+)\)',l)
    if len(m)==2:
        n+=1
        if any(ins(int(x),int(y)) for x,y in m): print('INSIDE',l)
print(n,'drops')
p='out/review-delta.json'; r=json.load(open(p))
r['coverage'].update({"I-11":"south wall of the valley, clean","J-11":"south-east nook closed, wall joined, as in the floor data","I-6":"bare paper on the hill in the middle: steep all round, 20 to 45 yalm, nobody climbs it"})
r['summary']="The map shows the one way there is, from the cave through the valley and up the raised way into the arena, true to the data and easy to follow. All walls join and nothing closes the way. One small matter of design is raised: the cave's tunnel is drawn like open ground."
r['remarks']={"decorator:wood-round-the-arena":"followed: there is no wood in the data. The 3D views from the arena, the raised way, the valley and from above show only grass, rock and spires, so none is to be drawn"}
r['new']=[{"role":"cartographer","cell":"G-5/b4","box":[790,660,996,742],"ids":["wall-t2d357","floor-1"],"severity":"low","category":"design",
"title":"The cave's tunnel looks like an open way",
"text":"From about x 790 to its mouth near x 990 the way out of the cave is a tunnel: mg view from 760,680 and from 1000,700 shows rock closed over it, and the surveyor's handoff cave says the same. The map draws it with solid walls and field floor, just like the open valley it leads into, so nobody sees that it lies under the hill. No game map shows it openly, so E-08 asks for a covered way: floor in the paper colour and two rm-s-trail sides from the chamber to the mouth, both ends open, with no line across. The round chamber round 728,678 stays floor with its solid wall, and the walls of valley and chamber end at the tunnel's two ends. If you read E-08 otherwise for a map without a game map, say so in your reply. Also in: F-5, F-6, G-6, H-5, H-6."}]
json.dump(r,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, 139/101 (Horlais Peak)

The map is true to the data and easy to follow. One low finding.

## Routes

- Cave chamber to the valley, by F-5, G-5, H-5: open all the way; raised that the tunnel looks like open ground (low).
- Valley round the hill in the middle, by I-5, J-5, K-6, K-7, K-8, K-9, J-10, I-11, H-10: open and wide, no line across; the nooks in L-6 and J-11 are closed, as in the data.
- Valley up the raised way into the arena, by H-10, G-9, G-8, G-7: no line across at the foot or at the top; the sides lie on the slab's rails in the height map.
- Cave to arena directly, by F-6 and G-6: no way, and the map shows none; the arena lies some 20 yalm higher.

There is no game map to lay beside the map.

## Checks

- reach: one closed floor, meant (closed-map); the brief has no exit.
- drops: the listed drops were held against the drawn floor; see "Unsure" for the bank behind the rim.
- wood-round-the-arena: no wood in the 3D views, so none is drawn.

## Unsure

- Whether E-08 holds for a cave on a map without a game map. An editor may prefer it open.
- Whether players can squeeze between the spires onto the bank behind the rim. The data does not say, and nobody has tried it in the game.
- The statue is a plain rectangle and the spires are plain outlines. Their places match the height map, but without a name a player may not know what they are.
""")
