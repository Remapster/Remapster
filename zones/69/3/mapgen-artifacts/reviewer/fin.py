import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the data and the game map closely: every way is open, the three hall drops have their ledges and arrows, and the passage at J-7 now has the small red arrow the remark asks for. The ice column of the east hall stands clear of the walls. One blemish is left, for compose: one side line of the passage at I-5 hooks round its open end."
d['remarks']={"decorator:drop-behind-passage-j7":"followed"}
d['coverage']['I-5']="passage to 69/4 is open, bends and fades out, but its east side line hooks round the open end, raised; the door flagged there is only the two side walls; behind the ring the way goes down in low rock steps, no single high drop seen, so no arrow asked for"
d['new']=[{"role":"compose","cell":"I-5/b3","box":[1138,658,1149,674],"ids":["floor-5"],"severity":"low","category":"design",
"title":"The side line of the I-5 passage hooks round its open end",
"text":"The way past the passage (floor-5) ends open between (1141,654) and (1146,669). Its east side line does not stop at the corner (1146,669): it turns there and runs on north-west along the open end to about (1143,661), fading. The other five passages have two side lines that simply fade out. Right is the same here: the line fades out at the corner and nothing lies across the open end (E-02). It is pale and leaves most of the end open, so nobody is misled."}]
d['changes']=[{"id":"F001","status":"fixed","why":"The outline of ice-column.east now runs from y 879.5 to 900 and x 1205 to 1225, on the ice of the texture. Floor shows all round it, also to the north wall and the rock corner at (1198,887), and the tail of one-way.east starts about 10 px south of it."}]
json.dump(d,open(p,'w'),indent=1)
