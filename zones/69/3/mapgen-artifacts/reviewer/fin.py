import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"F-10":"both tunnels and the loop follow the data, clean","F-11":"dead end, closed in the data and on the game map",
"J-7":"ledge and arrow right, high north to low south; ice-column.east sits a few px too far north, raised",
"I-7":"tunnel, hall edge and ledge follow the data; west half of ice-column.east, raised under J-7"})
d['summary']="The map follows the data and the game map closely: every way is open, the three hall drops have their ledges and arrows, and the six passages run on and fade. One blemish: the ice column of the east hall is drawn too far north and nearly touches the wall."
d['new']=[{"role":"decorator","cell":"J-7/a2","box":[1200,868,1230,902],"ids":["ice-column.east"],"severity":"low","category":"correctness","title":"ice-column.east nearly touches the north wall",
"text":"The outline runs from y 875.5 to 896, so only about 2 px of floor show between its line and the north wall of the hall (y 871 to 873), and the way round the north side looks shut. In the data the ice lies about 4 px farther south: the texture shows it from y 877 to 900 and x 1202 to 1227, and the steep part in the height map runs from y 880 to 897 and x 1205 to 1223. Right is the same column moved about 4 px south, centre near (1214,889), and no wider than now, so that floor shows all round it. The tail of one-way.east at (1224,898) then comes close: keep it clear of the column's line. Also in: I-7."}]
json.dump(d,open(p,'w'),indent=1)
