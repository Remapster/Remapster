import json
json.dump({"labels":[],"units":"px"},open("out/labels.json","w"),indent=2)
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="no-names-no-water":
        e["text"]="decor.svg has no shapes and labels.json is empty on purpose. The game map prints no name but the title, and the zone has no exits. The original's one name, Outpost, is left out: this zone's markers have no outpost (N-02, T-03, finding F002). The brief lists no water. The trees, ruins and castle towers of the texture map are not on the game map, the original does not draw them, and the table lists no change to them, so they stay out."
h.append({"id":"ruin-near-outpost-spot","for":["reviewer"],"applies_to":{"box":[1036,1072,1066,1108]},"text":"The texture map and 3D views show a dark, spired wall between rocks here, about 40 px north-east of where the name Outpost had its dot. It is one of the ruins that no-names-no-water leaves out, no outpost: this zone has no such marker, and the game map draws nothing here. A second wall like it stands farther off."})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"The label Outpost and its leader are taken out; labels.json is empty again. This zone's only marker is dynamis_threshold, the game map prints no name, and I have no remark that asks for the name here. One correction to the finding: the dot's spot is bare snow, but a dark, spired wall between rocks stands about 40 px north-east of it, near 1050,1090. It is a ruin like another farther off, not marked as an outpost, so it does not carry the name. See ruin-near-outpost-spot in the handoff.","changed":["building.outpost"]}],open("out/replies.json","w"),indent=2)
open("out/report.md","w").write("""# Decorator, 135/0 (Dynamis - Xarcabard), round r0

This map is an alternate of 112/0. The run is for a regeneration ticket: the original changed. There were no remarks and one finding.

- **F002, the name Outpost (H-9): fixed.** The label and its leader came over from the original and are taken out. This zone's markers have no outpost, and the game map prints no name there.
- **The decor:** unchanged, empty on purpose. The game map draws no landmark or water beyond the walls.
- **The closed ways (castle gate, tunnel to Uleguerand, east road):** no stairs, name or arrow stands behind them.

## Unsure of

- About 40 px north-east of the former name, near 1050,1090, stands a dark, spired wall between rocks. I take it for one of the zone's ruins, not an outpost. The game map does not draw it, so the map does not either.
- Nothing says that it is rocks that block the east road; the map shows a plain closed wall. The game map does not draw the rocks either.
""")
