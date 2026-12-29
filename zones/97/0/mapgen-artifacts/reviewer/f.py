import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The changes of this zone are nearly all there and in the right place: three gated ways and a cave to Fort Karugo-Narugo [S], a second cave, two closed ways, the Yagudo tower, platforms and watchtowers, and eight ramps in the Galesmouth. The lines of the ramps are drawn as built walls with ends cut off square, and at I-8 Drogaroga's Spine hides the way to the ramp."
d["coverage"].update({
"S10":"the five ramps at G-8, G-9 and H-8 lie where the data has them and their openings in the ledge are right, but their lines are straight and cut off square on bare earth: see the finding on wall-110 to wall-125. The rest is clean; Galesmouth is clear of the ramps.",
"S12":"the ramp at I-8 runs into the closed line of spine.bone, so its way up cannot be seen: a finding. Its lines wall-110 and wall-111 end square too. The platform and both watchtowers are right; places 55 and 61 are plants.",
"S17":"the ramp at F-10 is open at the ledge and in the right place; wall-124 and wall-125 end square: in the finding on the ramps. yagudo.hut.7 is right.",
"S19":"the ramps at J-9 and I-10 are open at the ledge and in the right place; wall-112, wall-113, wall-122 and wall-123 end square: in the finding on the ramps. yagudo.hut.10 is right; place 57 is plants.",
"S21":"wall-99 stands on the palisade and closes the whole width of the way; nothing is drawn behind it, and the Tahrongi Canyon name and arrow are gone, though the game map still draws the way.",
"whole":"no way, road, water or building of this zone is missing beside the original. The loose strip of rock at I-4 to J-7 in the texture has no walkable floor, so it stays out. Each exit arrow points along its way, and the nearest name is its own; the ways at C-7 and C-8 share one name between their arrows."})
ids=["wall-%d"%i for i in range(110,126)]
d["new"]=[
{"role":"cartographer","cell":"G-8/c2","box":[903,1005,927,1031],"ids":ids,"severity":"medium","category":"design",
 "title":"The lines of the eight ramps are built walls with ends cut off square",
 "text":"wall-110 to wall-125 are rm-s-wall_built: ruled straight, with cut corners, and all 16 free ends at the foot are cut off square. The ramps are smooth earth between grass and rock in the texture, with no brick or planks, so their lines are natural (W-01), and a line that ends in the open runs to a point (W-10). As they are, they look like small rooms or a maze sign on the cliff, not like a way down. Right: class rm-s-wall for these 16 lines, with the round turns of the texture, their upper ends still on the ledge, and their free ends tapering at the foot. Keep the ways between the lines open: check svgq.py reach after it. Also in: G-9 (two ramps), H-8, I-8, J-9, F-10, I-10."},
{"role":"decorator","cell":"I-8/b2","box":[1123,1002,1147,1018],"ids":["spine.bone"],"severity":"medium","category":"readability",
 "title":"Drogaroga's Spine hides the way to the ramp at I-8",
 "text":"The ramp at I-8 starts north of Drogaroga's Spine at about (1141, 1002) and runs under it to the south; the walkable floor goes through at x 1139 to 1143, more than 20 yalm below the bone. On the map the fill and both lines of spine.bone lie over the opening in the ledge, so the ramp looks like a closed pocket on the south side, and nothing on the north side shows that a way down starts here (svgq.py reach: the ink closes a way 5 px wide at 1141, 1010). Right: show the two sides of the way where the bone covers it as short dashed lines (rm-s-trail, L-05: something covers the line) on decorations, over the bone, from the north edge to the ramp's lines at about x 1138 and x 1144. The shape of the bone stays whole."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
