import json
s=open('scratch/draw.py').read()
for o,n in [("[(1247,1138,2),(1254,1134,4),(1264,1136,6)],[(1244,1153,2),(1252,1149,4),(1262,1152,6)],[(1243,1166,2),(1250,1162,4),(1260,1165,6)]",
"[(1246,1137,2),(1254,1136,4),(1263,1140,6)],[(1245,1151,2),(1253,1150,4),(1262,1154,6)],[(1244,1163,2),(1251,1162,4),(1259,1167,6)]"),
("(1278,1049,.9,0),(1248,1051,.9,1)","(1276,1053,.9,0),(1246,1052,.9,1)")]:
    assert o in s; s=s.replace(o,n)
open('scratch/draw.py','w').write(s)
h=json.load(open('out/handoff.json'))
h[0]['text']=h[0]['text'].replace("a spine in two pieces with loose ribs,","a spine in two pieces with ribs and one loose rib beside it,").replace("and four loose ribs near (1255, 1149)","and three loose ribs near (1254, 1151); the game has four there, but two lie only 5 px apart and are drawn as one")
h[1]['text']="Giant broad-leaved plants, drawn with the palm stencil as the nearest one there is. The game has three in the north about 10 px apart; two stand for them, 30 px apart, as three do not fit at this size. Leaf tips of the right one still reach the wall line. The fourth, in the south, has its foot lower on the map than the real trunk, so that its crown lies near the real leaves."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The ribs in J-9 are now narrow, curved, closed outlines with paper inside, thick at the east end and pointed at the west end, at their places in the texture. There are three in place of four: the two northern ones lie only 5 px apart and are drawn as one. The stroke that lay apart in G-5/d1 has the same shape now, as bones-spine-loose.","changed":["bones-east-ribs","bones-spine-ribs","bones-spine-loose"]},
{"id":"F002","reply":"fixed","text":"Two plants stand for the three, their feet 30 px apart and clear of the walls; giant-plant-3 is gone. The ground is only about 60 px wide there, so the outermost leaf tips of the two still come close to each other, and those of giant-plant-1 reach the wall line. No leaf lies over the other's trunk.","changed":["giant-plant-1","giant-plant-2","giant-plant-3"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("a standing rib, two lying tails, four loose ribs in the south-east.","a standing rib, two lying tails, three loose ribs in the south-east.").replace("- The four giant plants in the east, with the palm stencil.","- The giant plants in the east, with the palm stencil: three drawn for the four in the game.")
r+="""
## r1

- F001: the loose ribs in J-9 and the one in G-5 are curved outlines now. Three stand for the four in J-9, as two lie too close together to draw both.
- F002: two plants in place of three in J-8, 30 px apart. A few leaf tips still reach the wall line, as the ground there is narrow.
"""
open('out/report.md','w').write(r)
