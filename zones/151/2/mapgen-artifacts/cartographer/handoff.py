"""Rewrite the entries of out/handoff.json that changed in r0 of 2026-12-27."""
import json

P = "out/handoff.json"
h = {e["id"]: e for e in json.load(open(P, encoding="utf-8"))}
h["ring-openings"]["text"] = (
    "The two large openings inside the ring are holes (W-11): open drops of about 16 yalm to the floor of a hall "
    "on map 151/1. Both outlines are closed and marked data-hole, and compose fills them. They get no red arrow (E-09).")
h["open-ends"]["text"] = (
    "Four corridors end open on purpose, where they go on in another map of the zone: (896, 864), (1280, 992), "
    "(832, 1120), (1152, 1184). The 36 px of floor past each is context and fades out (E-02, E-03); each runs "
    "straight on, as seen in 3D. The two at (896, 864) and (1152, 1184) lead out into an open yard. The north "
    "corridor is not one of them: a stone wall about 6 yalm high closes it at (992, 782).")
h["secret-wall"]["text"] = (
    "The wall across the south hall at x 1085 holds the stone door _47n; the game map leaves the wall out. The door "
    "is a panel 4 yalm wide in the middle, so the opening is now as wide as that, about 7 px between the ink (it was "
    "wider before): R-06, R-07. No sign and no label. The wall stands about 1 yalm west of its true place (x 1086.7) "
    "to keep clear of the grid line at x 1088.")
h["ring-ground"] = {
    "id": "ring-ground", "for": ["decorator", "reviewer"],
    "applies_to": {"box": [904, 966, 1082, 1146]},
    "text": "The ring has the natural ground colour and uneven lines, the corridors and halls the laid one and "
            "straight lines (W-01, W-02, F-01). The colour changes at the mouth of each corridor, on purpose. The "
            "game's texture is the same earth in both, so the walls decided it, not the texture."}
h["stairs"] = {
    "id": "stairs", "for": ["decorator"],
    "text": "Stairs seen as dark bands in the texture, left as plain floor. North corridor, x 1114 to 1126: y 778-790, "
            "804-815, 842-854, 869-879. Its top part, y 730 to 742: x 1034-1046, 1060-1072. West corridor, y 1114 to "
            "1126: x 784-795, 810-822. The positions are read off the picture, to about 2 px."}
json.dump(list(h.values()), open(P, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
