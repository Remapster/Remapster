import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map does what the five new remarks ask: the ledges run on to the cliff, the bank of Fountain of Partings is closed with its red arrow, and the crystal ridges are chains over one wall. All six exits have their way, name and arrow, and nothing misleads a player. One blemish is left: a field wall in H-12 is drawn at about half its length."
d['remarks']={
"cartographer:partings-ledge-closed":"followed: ledge-4 meets the west wall at (558, 1284) and the east wall at about (620, 1318), no gap is left",
"cartographer:ledges-to-the-cliff":"followed: all 14 ledges end on the cliff line at the points given; their other ends, the opening near (1103, 1313) and the ends of ledge-1, 9, 16 and 22 are open",
"cartographer:crystal-chain-walls":"followed: one wall on each middle line, wall-905 to wall-908, and ledge-25 to ledge-33 are gone. Only the ids differ, as compose refuses chain-wall-1 and so on. wall-908 stays open in the north, where the ground leads round its tip",
"decorator:partings-drop-arrow":"followed: the small red arrow crosses ledge-4 at (576, 1297) and points north",
"decorator:crystal-ridges-as-chains":"followed: chain.1 to chain.5 lie on the points given and read as links"}
d['new']=[{"role":"cartographer","cell":"H-12/c4","box":[1031,1575,1045,1594],"ids":["wall-tdc0eb"],"severity":"low","category":"correctness",
"title":"A field wall is drawn at about half its length",
"text":"wall-tdc0eb is drawn from (1033, 1592) to (1039, 1584), 10 px long. The texture map and the height map show the wall from (1033, 1592) to about (1043, 1577), some 18 px, as long as the field walls beside it; measure.py drops lists the missing part from (1043, 1577) to (1040, 1583). It misleads nobody, but looks like a dot beside its neighbours. Right looks like the same line led on to (1043, 1577). No tree or label stands there."}]
d['changes']=[{"id":"F014","status":"fixed","why":"wall-taae10, wall-t57462 and wall-t31c7b match the texture map in place and length, and no tree stands on them."}]
d['coverage']['H-12']="wall-tdc0eb is drawn at about half its length; wall-t57462 has its full length now, ledge-18 meets the cliff at (983, 1580), trees clear"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
