import json
json.dump({"labels":[{"id":"door.foret-de-hennetiel","type":"door","anchor":{"map":[925,727]},
"label":{"text":"Foret de Hennetiel","offset":[-110,-2],"align":"center"},
"note":"brief: table of exits, \"Teleport to\" Foret de Hennetiel (262) at (925, 727), people only leave here; named by N-02. The game map prints no name here."}],"units":"px"},open("out/labels.json","w"),indent=2)
h=[e for e in json.load(open("out/handoff.json")) if e["id"]=="pond-mouths"]
h[:0]=[
{"id":"arrival-without-name","for":["reviewer","editor"],"applies_to":{"box":[842,1290,885,1328]},
"text":"Remark ticket-2026-12-31 asks for the name Ra'Kaznar Inner Court at the teleport in G-10. It is left out on purpose. The brief's table of exits marks that point (866, 1314) as \"Teleport from\", people only arrive here, and N-02 says that places of arrival have no name; the remark quotes N-02 without that sentence. The style guide ranks before the remark. One thing speaks for the remark: the marker in features.geojson is called zone_to, with zone 276. Editor, please confirm the direction: if people can leave here for Ra'Kaznar Inner Court, the brief's data is wrong and the name belongs here, type door. The walls stay closed either way, which also bears on F001."},
{"id":"foret-teleport-named","for":["reviewer","editor"],"applies_to":{"box":[720,705,950,755]},
"text":"The name Foret de Hennetiel in G-6 is new and the remark ticket-2026-12-31 does not ask for it; it says nothing else needs to change. N-02 asks for it: the brief's table marks (925, 727) as \"Teleport to\" Foret de Hennetiel (262), people only leave here. The crystals stand at that point. It is a teleport and no opening: the walls stay closed, and there is no exit arrow."}]
json.dump(h,open("out/handoff.json","w"),indent=2)
open("out/report.md","w").write("""# Decorator, map 272/2, round r0 (regeneration ticket)

## Remark ticket-2026-12-31: not done as written

- **Ra'Kaznar Inner Court (G-10) is not named.** The brief's table of exits marks the point (866, 1314) as "Teleport from": people only arrive here. N-02 gives places of arrival no name. The remark quotes N-02 without that sentence, and the style guide ranks before it.
- **Foret de Hennetiel (G-6) is named instead**, type door, left of the dead end. The brief marks (925, 727) as "Teleport to", people only leave here, so N-02 asks for this name. The remark does not ask for it.
- The walls stay closed at both, with no arrows. Water and all else are unchanged.

## Unsure

- The direction of the teleport in G-10. The brief says arrival only, but the marker in features.geojson is called zone_to, with zone 276. If people can leave here for Ra'Kaznar Inner Court, the data needs correcting and the name belongs here after all. An editor or a look in the game can settle it.
- The brief calls both teleport positions set by hand and not exact. At G-6 the crystals in the texture stand at the same point.
""")
