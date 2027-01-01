import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All six hollows that ticket-2026-12-31 names are in the brief's table as deep water and are now ponds, with no wall across any way; the three side caves and the rest of the cave are as they were. All four passages are open and the map is easy to follow. Only a blemish is left: the shores people wade across in the tunnels are as strong as those of any pond."
w="followed: the brief's table lists all six hollows as deep water, and each is now "
d['remarks']={
 "cartographer:ticket-2026-12-31": w+"cut out of the floor along the edge of the hollow in the data, with no wall across the way",
 "decorator:ticket-2026-12-31": w+"filled with the pond colour up to its shore, with a thin edge and no gap to floor or wall"}
d['new']=[{"role":"cartographer","cell":"H-7/b1","box":[994,846,1010,866],
 "ids":["pond-north-tunnel-edge-1","pond-north-tunnel-edge-2","pond-southwest-tunnel-edge-1","pond-southwest-tunnel-edge-2","pond-east-tunnel-edge-1","pond-east-tunnel-edge-2","pond-far-east-tunnel-edge-1","pond-far-east-tunnel-edge-2"],
 "severity":"low","category":"design",
 "title":"The shores people wade across in the four tunnels are not lighter",
 "text":"Four ponds fill a tunnel from wall to wall, and people walk on through the water. Their eight shore lines across the way have the same strength as the edge of a pond nobody crosses (rm-s-water_edge, 60 %). S-04 wants a much lighter line where players walk into the water to cross it, so that the way does not look shut. Right: on the same points, the cartographer draws these eight shores in walls as rm-s-water_edge with data-landing=\"1\", which compose makes lighter, and tells the decorator in a handoff to take out its eight edge lines named here, so that no shore is drawn twice. The pond fills stay, and so do the edges of the two ponds in the big cavern and of the three side caves. Also in: G-9, J-7, J-8."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
