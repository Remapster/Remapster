import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(root, "out", "review-delta.json")
d = json.load(open(p))
d["summary"] = (
    "The decorator's four changes are right: the lake has the colour of the river, the gates have their towers, "
    "the vegetable beds meet the wall without a second line, and the Rhinostery's leader keeps clear of the bed. "
    "Nothing new is wrong. Two low findings for the cartographer stay open, as that role did not run: "
    "the narrow gate openings and the islet's line.")
c = d["coverage"]
c["K-9"] = "East edge of the Rhinostery's ground and the shore unchanged; clean."
c["L-9"] = "South-east shore unchanged; clean."
c["K-10"] = "Shore unchanged, water even up to the line; clean."
d["new"] = []
d["changes"] = [
    {"id": "F001", "status": "open",
     "why": "The walls are unchanged, as the cartographer did not run: about 6 px are clear at the south gate and 8 px at the west gate, where the piers leave about 10. The new towers do not touch the openings, so wall-7, wall-8, wall-1 and wall-2 can still be drawn back at their free ends."},
    {"id": "F002", "status": "open",
     "why": "wall-t28aa7 is unchanged, as the cartographer did not run: the islet's line is still at full strength."},
    {"id": "F003", "status": "fixed",
     "why": "On both beds the green reaches the wall and no brown line runs beside it; the thin edge is left on the west and south side and ends on the wall. The half px of green under the wall, which decor-check lists, does not show."},
    {"id": "F004", "status": "fixed",
     "why": "The leader rises straight from the dot at x 1264, 16 px from the bed, bends on free paper and crosses the shore and the edge of the ground at right angles."},
    {"id": "F005", "status": "fixed",
     "why": "water.pond is rm-f-water and looks the same as the Blacktea River; shape and shore line are unchanged, and floor, shops and bridges stand out well on it."},
    {"id": "F006", "status": "fixed",
     "why": "Four eight-sided towers, 18 px wide with paper inside, stand on the octagons of the height map. The street's edges and gate walls end on them without a gap, and they cover no way and no opening. What decor-check lists there is meant."},
]
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)

open(os.path.join(root, "out", "report.md"), "w").write("""# Review of map 94/2, Windurst Waters [S], after the decorator's second visit

All 34 cells looked at. F003, F004, F005 and F006 are fixed. F001 and F002, both low and both for the cartographer, stay open because that role did not run. No new findings.

## What I am unsure of

- **F005 and F006, the comparison with 94/1.** My data shows this map only. I checked that the lake has the river's colour and that the towers have the size and classes the findings ask for, but I did not see 94/1 itself.
- **F002, the islet's line.** The cartographer kept it at full strength as coast (S-04). I read F-03 and S-02 as half opacity for every part nobody can reach. The editors may see it otherwise.
- **Blacktea River's name** stands about 145 px from the river's end. Its position is a given one, so I raised nothing. The lake now has the river's colour and lies closer to the name than the river does, so a reader may take the name for the lake's. The editors may want to give another position.

## The checks

- reach, lint, doors and drops list the same as in the last review; those spots were judged then.
- labels and leaders: nothing listed.
- decor-check lists the four towers and the two beds on walls: all meant, and right in the picture.
""")
