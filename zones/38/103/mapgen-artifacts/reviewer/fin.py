import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five floating grounds are true in shape, closed all round and easy to tell apart; walls, fences and both openings match the data. The five small ruins are drawn shut although people walk into them, and the tall columns of the south-east ground are nearly all missing."
d['remarks']={"decorator:wood-round-the-arena":"followed"}
d['new']=[
{"role":"decorator","cell":"I-4/d1","box":[1174,454,1194,474],
 "ids":["small-ruin-north-east","small-ruin-north-west","small-ruin-west","small-ruin-south-east","small-ruin-south"],
 "severity":"medium","category":"wrong","title":"The five small ruins are drawn as closed boxes, but all four sides are open",
 "text":"Each small ruin is a closed square of thick lines with paper inside, so it reads as a block nobody can enter. In the 3D view (from 1184,482 looking north, and from 1205,485 looking north-west) it is four corner pillars with a low broken wall running out from each. Between the pillars there is only a broken beam about 6 yalms up; under it all four sides are open. The step is half a yalm and floor, the walkable floor runs through, and the barrier data has nothing there. In the south-east ruin the brief puts the way back to 38/0, at (1249,919), so a player must see that they can walk in. Right would be: the four pillars as small corner marks and the four diagonal walls as they are, no line along the four sides, and the ground's colour inside instead of paper. All five alike (Z-01). Also in: F-5, F-7, J-7, H-11."},
{"role":"decorator","cell":"J-8/d3","box":[1168,970,1325,1115],
 "ids":["pillar-9","pillar-10"],
 "severity":"low","category":"missing","title":"The tall columns of the south-east ground are missing",
 "text":"In the 3D view (from 1267,1125 looking north, and from 1295,1040) this ground is a field of tall square columns, the thing that tells it from the other four. The map has two squares, pillar-9 and pillar-10, and both stand at low broken wall crossings, while the tall columns are left out. The height map cuts the columns off and shows each only as a faint square ring, about 2 px wide. The rings are near (1171,973), (1174,1014), (1174,1053), (1190,1107), (1232,1091), (1251,1110), (1267,1110), (1270,982), (1290,982), (1302,1037), (1302,1101), (1309,1011) and (1322,1082). I saw the ones at (1267,1110) and (1302,1037) in 3D as tall columns; check the others with mg view. Right would be the same small square as pillar-11 and pillar-12 at the tall columns, fewer where they crowd. Also in: I-8, I-9, J-7, J-9."}]
c=d['coverage']
c['J-9']="rim in place; pillar-10 stands at a broken wall crossing, the tall columns nearby are missing (finding at J-8)"
c['I-8']="western edge right; pillar-9 stands at a broken wall crossing, tall columns nearby are missing (finding at J-8); low wall fragments are left out, the barrier data has none"
c['J-8']="the large opening has a closed line and paper inside, as gap-south-east says; wall-9 matches the barrier data; the tall columns are missing (finding)"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 38/103 (Apollyon)

## Routes

No floor joins the five grounds and the data has no zone line, so each ground was walked from its small ruin to all its ends.

- North-west ground: small ruin (F-5) to the west tip (E-5), the north bay (G-4), round the gap (G-5), the south-east tail (H-5, H-6) and the south tail (G-6). All open, every end closed.
- North-east ground: small ruin (I-4) by J-4 to the northern graves, the fenced graveyard (J-5), the west spur (I-5) and the tail (K-5, K-6). All open; the fences leave ways on both sides.
- West ground: small ruin (F-7) by G-7 to the trees (G-8), the east bay (H-8) and the south tail (G-9, F-9, F-10). All open.
- South-east ground: small ruin (J-7) round both sides of the large opening (I-8, J-8, K-8) to the south spur (J-9, I-9, I-10, J-10). All open. Raised: missing columns.
- South ground: small ruin (H-11, G-10, G-11) to the brick building (H-11, I-11, H-12, I-12), the east lobe (I-11) and the south lobe (H-13). All open; the ways between the walls and through the arcade can be read.
- Into the small ruins: raised, all five look shut.

## Checks

- lint: the loose ends are the free ends of fences and ruined walls; they are right.
- reach: the five cut-off grounds are meant; the data has no floor between them.
- drops: rubble, low wall remains and pillars. None is a ledge that people need.
- decorator:wood-round-the-arena: the 3D views show trees only on the grounds and empty air past the edges, so no wood is right.

## Unsure

- What one sees in the two openings (G-5, J-8), sky or black. Sky keeps them as drawn, black makes them pits. An editor must say.
- The chest and the four memory receptacles of the brief lie off every ground. Their positions look wrong; this is for the data.
- Whether the brick corner wall-14 (I-12) and the fences of the northern graveyard (J-4) stop people. The barrier data has neither; the first is drawn, the second is not.
- Not all thirteen column places were looked at in 3D, only two for sure.
- There is no game map, so which things count as landmarks is a judgement.
""")
