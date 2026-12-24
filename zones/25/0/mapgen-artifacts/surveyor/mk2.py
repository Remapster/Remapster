import json
t=json.load(open('scratch/b.json')); ops=t['trims'][0]['ops']
ops[0].update(names=["_tab_w01*","_tab_sugi*","_rat_w05p_m"],why="the trees, whose crowns lie over the ground people walk on")
ops.append({"op":"cut","above":3,"why":"the rock over the tunnels, the roofs of the two huts, and the high ground that leans over the floor"})
for b,h,w in [
 ([253.5,314.4,256.5,317.4],12,"at H-9, to the south"),
 ([346.4,261.6,349.4,264.3],12,"at K-8, to Tavnazian Safehold"),
 ([210.7,221.7,213.7,224.3],36,"at G-7, to the door _0p2"),
 ([237.7,122.6,240.3,125.6],28,"at G-4, to Sacrarium"),
 ([354.5,319.7,357.4,322.4],-12,"at K-10"),
 ([175.7,210.6,178.4,213.6],36,"at F-7, to the door _0p3")]:
    ops.append({"op":"cut","h":h,"box":b,"why":"rock arch over the tunnel mouth "+w})
json.dump(t,open('out/trim.json','w'),indent=1)
