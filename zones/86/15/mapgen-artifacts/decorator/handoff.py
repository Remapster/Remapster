import json
p='out/handoff.json'; h=json.load(open(p))
h+=[{"id":"tunnel-ponds","for":["reviewer"],"text":"The four ponds across the tunnels, (1000, 856), (940, 1128), (1304, 936) and (1320, 980), and the two in the big cavern, (992, 976) and (1012, 1000), are meant, though the game map and the 3D view show no water (ticket-2026-12-31, W-12): the brief lists each as a deep hollow. In the tunnels the thin lines across the way are shores, no walls; people walk on through the water.","applies_to":{"box":[929,846,1331,1144]}},
{"id":"burrow-water","for":["reviewer"],"text":"The brief's table of hollows also has deep water at (928, 1113), (1014, 845) and (1332, 969). These points lie in small burrows beside the tunnel ponds, which the floorplan leaves out as the game map does, so no water is drawn there.","applies_to":{"box":[925,840,1336,1124]}}]
json.dump(h,open(p,'w'),indent=1)
