import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes']=[
{"id":"F005","status":"open","why":"still so: the floors inside ledge-t180d3, ledge-t892c8, ledge-td8376 and ledge-t9421b have no shadow, and the new height tone does not set them off from the walkways either. compose has not replied"},
{"id":"F006","status":"fixed","why":"wall-110, wall-111 and wall-112 have full strength. The 3D view shows the bed running level through open arches at both ends of the tunnel"},
{"id":"F007","status":"fixed","why":"pillar.west-1, pillar.west-2, pillar.west-3 and pillar.middle have full strength, like the walls of their rooms"},
{"id":"F008","status":"fixed","why":"with map 1's three heights the north and south tunnels, their round rooms and the channel beds are a shade darker than the walkways, also at the way at (832, 800). The middle hall in the plain tone is fine, as it is less than one step above the main floor. The west tunnels still have the plain tone; that is not the cartographer's to fix, and the new finding for data on E-9 carries it"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
