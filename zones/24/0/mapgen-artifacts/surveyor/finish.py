import json
p='out/trim.json'; t=json.load(open(p))
for o in t["trims"][0]["ops"]:
    o["why"]=o["why"].replace("north way in K-7","way in K-6").replace("lookout in G-8","lookout in H-8")
    if o.get("box")==[341,201,346.3,205.8]: o["box"]=[340.3,201,346.3,205.8]
json.dump(t,open(p,'w'),indent=1)
def h(i,f,x,b): return {"id":i,"for":f,"text":x,"applies_to":{"box":b}}
C=["cartographer","reviewer"]; A=["cartographer","decorator","reviewer"]
json.dump([
 h("trees-removed",A,"All trees and tree-like bushes are removed (meshes _tab_w0*, _rat_w0*, _tab_sugi*): their crowns hid the ground. The game map draws trees on the meadows; take their places from the game map, not from the field trim.",[88,64,432,424]),
 h("tunnels-opened",C,"Six ways run under rock and are opened by cuts: west to the exit at (607, 1104) px, south-west to the exit at (767, 1200) px, the north end of G-6, J-8 to K-8, K-8, and K-6. The white rectangles round them are cut hill, not a gap in the land and not an edge; do not draw their straight sides. The game map draws ways at these places.",[143,176,366,310]),
 h("hill-over-tunnel-mouths",C,"At the mouths at (344, 203), (337, 244), (324, 265) and (359, 260) map units the hill above also counts as walkable floor. The field trim shows the tunnel there, so a few square map units of hilltop show in no trim. The game map draws hills there, not floor.",[322,201,361,267]),
 h("square-floor-edges",C,"The walkable floor has long straight, square edges and covers high ground between the valleys. They look like tile edges in the data, not walls. Compare with the valleys the game map draws before drawing floor or lines there.",[136,178,384,326]),
 h("hut-roof",A,"The roof of the hut in G-6 is removed to show its floor. It is a hut open on some sides with a ramp up to it; the two doors of the brief, _0o0 and _0o1, stand at its east side.",[228.5,192.5,234,196.5]),
 h("lookouts",A,"Three wooden lookouts, at (188, 225), (247, 256) and (264, 313) map units. Their roofs are cut to show the platform; the ground under each platform stays hidden (about 1 to 2 square map units each) and is plain ground.",[186,223,266,315])
],open('out/handoff.json','w'),indent=1)
