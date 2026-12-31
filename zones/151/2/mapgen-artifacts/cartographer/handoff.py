import json
P = "out/handoff.json"
h = {e["id"]: e for e in json.load(open(P, encoding="utf-8"))}
h["pillars"]["text"] = (
    "Four rock pillars shut the ring (ring-pillars), at about (914, 1032), (914, 1077), (1006, 1098) and (1033, 978). "
    "Each is solid rock from the ring's outer wall to the outline of the hole, with bare paper inside and no floor. "
    "The game's map does not draw them. No gap is meant beside them, also not along the hole. The ring is now three "
    "parts, joined only by the corridors and the chamber at (1056, 1120). The drops that the drops check still lists "
    "here lie inside the rock.")
h["ring-openings"]["for"] = ["decorator", "reviewer", "editor"]
h["ring-openings"]["text"] += (
    " Question for the editor: stops.geojson has an unseen wall, both ways, along most of both edges, but none along the "
    "west part, about (925, 1037) to (960, 1048) on the north hole and (960, 1064) to (924, 1083) on the south one. "
    "Can people drop in there? If yes, they stay holes, as drawn. If an unseen wall stands there too, both are pits by "
    "W-12 (data-pit), with the same outlines.")
json.dump(list(h.values()), open(P, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
