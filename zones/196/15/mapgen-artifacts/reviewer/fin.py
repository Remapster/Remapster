import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: every tunnel, cavern and passage is open and matches the game map. All three new remarks are followed: the raised ground of the hall and the eleven shelves are bare paper inside full outlines, and the outer covered ways bend as the real tunnels do. No findings."
d['remarks']={k:'followed' for k in ("cartographer:hall-raised-ground-paper","cartographer:north-ways-bend","cartographer:shelf-outlines-closed")}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
