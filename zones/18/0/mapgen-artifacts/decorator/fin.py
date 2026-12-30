import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('left-out-small','transference-exit')]
h.append({"id":"left-out-small","for":["reviewer"],"applies_to":{"box":[450,320,1670,1760]},"text":"Left out on purpose, and not on the game map: seven small round spiky things about 6 px wide, at about (1440,448), (1312,1088), (1568,1216), (800,1088), (480,1088), (995,1475) and (1440,1408); and the bare trees that the 3D view shows standing apart on the floor, such as near (800,1106) and (1485,1015). L-09 would allow the trees, as they grow in the zone itself. If they are wanted, the stencils are tree-bare-1 to -3; I have not measured where each stands."})
h.append({"id":"transference-exit","for":["reviewer"],"applies_to":{"box":[1296,1200,1340,1236]},"text":"The brief lists an exit to the Hall of Transferrence at (1325,1220), set by hand, not exact and without an id. It has no label, as the brief says such an exit has none. The spot is the round platform round-platform-south-east at the promyvion_exit marker, not a door or gate."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
