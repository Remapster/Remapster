import json
p="out/labels.json"; d=json.load(open(p)); l=d["labels"][0]
l["id"]="exit-name.xarcabard"
l["label"]["text"]="Xarcabard"
l["note"]="brief: table of exits, Xarcabard (112) at (1322, 1178), set by hand; the game map prints no name here (N-02, F003). Anchor about 12 px west of it, on the floor in front of the closed road, clear of both walls"
json.dump(d,open(p,"w"),indent=2,ensure_ascii=False)
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="no-names-no-water":
        e["text"]="decor.svg has no shapes on purpose, and labels.json has one name only: Xarcabard at J-9, the way out at the marker dynamis_threshold (brief, table of exits; N-02, finding F003). The game map prints no name but the title. The original's name Outpost is left out: this zone's markers have no outpost (N-02, T-03, finding F002). The brief lists no water. The trees, ruins and castle towers of the texture map are not on the game map, the original does not draw them, and the table lists no change to them, so they stay out."
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
