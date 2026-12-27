import json
V=[(1120,840,1115,1120),(1120,888,1120,1125),(800,1032,795,800),(800,1080,800,805),(928,1160,928,933),(928,1208,923,928),(1312,1032,1307,1312),(1312,1080,1312,1317),(1120,1224,1115,1120),(1120,1272,1120,1125)]
H=[(648,1120,1115,1120),(696,1120,1120,1125),(968,928,928,934),(1000,928,922,928),(1032,928,922,928),(1080,928,928,934),(840,992,986,992),(888,992,992,998),(1032,992,992,997),(1080,992,987,992),(968,1120,1120,1125),(1016,1120,1115,1120),(840,1248,1248,1253),(888,1248,1243,1248),(1160,1184,1179,1184),(1208,1184,1184,1189)]
cell=lambda x,y:'ABCDEFGHIJKLMNO'[(x-64)//128]+'-'+str((y-64)//128+1)
cs=sorted({cell(a,b) for a,b,_,_ in V+H}-{'H-7'})
hs='; '.join(f'x {x}: open y {a}-{b}' for x,y,a,b in sorted(H) if y in(928,992) and (x,y) not in((1032,992),(1080,992)))
ns='; '.join(f'({x}, {y}): open {"x" if (x,y,a,b) in V else "y"} {a}-{b}' for x,y,a,b in V[:4]+H[:2])
ss='; '.join(f'({x}, {y}): open {"x" if (x,y,a,b) in V else "y"} {a}-{b}' for x,y,a,b in V[4:]+[h for h in H if h[:2] in((1032,992),(1080,992)) or h[1] in(1120,1248,1184) and h[0] not in(648,696)])
t=("Brick walls stand across the halls and corridors here, floor to ceiling, each with one narrow doorway beside the middle. Maps 167/17 (its group cross-walls) and 167/15 (wall-5, wall-6, wall-13, wall-14, wall-19, wall-20) draw the same kind of wall; this map draws none of them, so its ways look clear from side to side (Z-01, and R-06 on the dungeon page: a doorway has its true width). "
"They show as thin white bars in the texturemap and as walls in mg view, e.g. --at 1123,832 --yaw 180. Right: two short built wall lines at each, from the side walls to the doorway, open between, as map 167/17 has them; where the shorter side is under about 2 px, the side wall is enough. "
f"The two wide halls (y 928 and y 992): {hs}. The narrow corridors: {ns}. The sewer corridors, where the wall also spans the channel: {ss}. Measured from the texturemap, to about 1 px. Also in: {', '.join(cs)}.")
d={"format":"remapster-review-delta/1",
"summary":"The three maps fit together: the stairs between 167/16 and 167/17 lie at the same place and are open on both, and the trap doors lead to rooms that are drawn below. Names, floor and stairs agree. One thing is not of one hand: the cross walls with a narrow doorway are drawn on 167/15 and 167/17 and left out on 167/16.",
"new":[
{"map":"167/16","role":"cartographer","cell":"H-7","box":[960,914,1088,942],"ids":[],"severity":"medium","category":"missing","title":"The cross walls with a doorway are left out, though 167/15 and 167/17 draw them","text":t},
{"map":"167/15","role":"cartographer","cell":"H-6","box":[1008,778,1040,790],"ids":["wall-te9dbd","wall-td3508"],"severity":"low","category":"missing","title":"The gate wall before the stairs to Chateau d'Oraguille is not drawn","text":"At y 784 the same gate wall stands across the hall as at y 1007, where wall-19 and wall-20 draw it: the texturemap shows a white bar from each side, and mg view --at 1024,800 --yaw 0 shows the wall with an open gate. Right: two short built wall lines at y 784, from x 1011 to 1017 and from x 1037 to 1030, open between, as at y 1007."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Zone review r0, zone 167

Two findings: one medium on 167/16 (cross walls left out), one low on 167/15 (the gate wall at the north exit).

What I am unsure of:

- **Cross walls on 167/16.** There are 26, and the game map shows none, nor does it on the two other maps. The style guide asks for the true width of a doorway, so I want them drawn. In the 12 px corridors they will be small. If the editors find that too busy, they should go from all three maps alike.
- **The brown pits on 167/16.** In the 3D view the lower walls of the basins are darker up to a level line, as if water stood in them. I could not tell whether it is water. The game map draws no water there and no map of the zone does, so I raised nothing. An editor who knows the place may want to look.
- **The trap doors.** `passages.json` lists only the stairs. By position, the trap door on 167/15 lies over the north room of 167/16, and those in two rooms of 167/16 lie over the two square rooms of 167/17. The style guide has trap floors as plain floor without a label, so the maps do not show these ways down. The trap doors in the corridors of 167/16 I did not follow one by one.
""")
print(t); json.load(open('out/review-delta.json'))
