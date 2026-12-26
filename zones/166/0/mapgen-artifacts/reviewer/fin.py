import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['G-12']="the way to East Ronfaure is open and fades, but stops before its turn south; the arrow and the name are clear of lines"
d['summary']="The whole pass is there and matches the game map: every tunnel, chamber and fork, both halls and both exit names, with whole walls and every way open. One fault to fix: the way past the East Ronfaure exit stops before its turn south. Two blemishes go to compose: the light border of the red arrow washes out the walls, and high ground is no lighter than the main floor."
d['new']=[
{"role":"cartographer","cell":"G-12/a2","box":[830,1494,878,1550],"ids":["floor-5"],"severity":"medium","category":"missing",
"title":"The way to East Ronfaure stops before its turn south",
"text":"floor-5 ends on a slanted edge from (853,1524) to (865,1514), so the open end faces south-east. The game map draws the way on round the bend and straight south to about y 1545, and the texture and height maps show its floor to y 1536 at x 849 to 873. E-02 asks for the way as far as the game map draws it. Right: floor-5 follows the bend of the texture and ends level, open to the south, at about y 1536 or a little beyond. The exit's arrow (exit.zone_line:z4m0, anchor (859,1519)) then has to start at the new end; that is the decorator's, after this."},
{"role":"compose","cell":"E-10/d4","box":[650,1264,692,1376],"ids":["one-way.ledge-south-west","wall-te2e15","wall-t54790","ledge-tfe22d"],"severity":"low","category":"readability",
"title":"The red arrow's light border washes out the walls and the ledge",
"text":"The tunnel is about 14 px wide and the arrow's head about 20, so the head lies on both walls. Its light border also fades wall-te2e15, wall-t54790 and the ledge itself to a pale brown, so the walls look broken there. L-06 lets a halo take away fills but no line. Right: the border lies under the wall lines, or takes nothing from them. The arrow's place and direction are right, and the ledge is real. Whether the arrow may be smaller in so narrow a way is for the editors. Also in: E-11."},
{"role":"compose","cell":"L-4/a4","box":[1440,530,1540,560],"ids":["tone.L0.b0","floor-1"],"severity":"low","category":"design",
"title":"High ground is no lighter than the main floor",
"text":"`mg tone` gives the main floor as 5.96 yalm and one step of tone as 15 yalm. The ground at the Beaucedine Glacier end (about 66 yalm) and in the north-west chamber (about 46) still has the plain natural colour #eac883, the same as ground near the main floor; map.svg has tones only for the main floor and two steps below it. H-01 asks for higher floor to be lighter, so the climb of 60 yalm to the north does not show. If natural ground is kept from getting lighter on purpose, this can be accepted. Also in: D-5, E-5, K-4, K-5."}]
json.dump(d,open(p,'w'),indent=1)
