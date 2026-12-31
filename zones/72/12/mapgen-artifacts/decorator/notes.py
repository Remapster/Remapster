import json
p="out/handoff.json"
h=[e for e in json.load(open(p)) if e["id"]=="exit-names-one-line"]
assert len(h)==1
tp="The two teleporter platforms of this hall are the stencil teleporter-aht-urhgan, 20 px instead of its own 24, upright: the remark platform-stencil asks for this size and these middles. The game map has none of them; they are in the texture."
na="No one-way arrow at the ledge to the low part of the hall, on purpose: the remark no-drop-low-hall says that nobody can drop there, and stops.geojson has an unseen wall along the whole edge, both ways. The ledge line stays without a gap."
h+=[{"id":i,"for":["reviewer"],"text":t,"applies_to":{"box":b}} for i,t,b in [
 ("teleporters-nw",tp,[886,864,948,911]),("teleporters-se",tp,[1137,1100,1184,1162]),
 ("no-arrow-nw",na,[836,888,956,924]),("no-arrow-se",na,[1124,1092,1160,1212])]]
json.dump(h,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Decorator, map 72/12, round r0 (regeneration ticket)

- platform-stencil, done: the four teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (938, 874), (896, 901), (1174, 1110) and (1147, 1152). The eight old `platform-*` shapes are out.
- no-drop-low-hall, done: both one-way arrows were already gone from the file I was given, and I drew no others. The ledge lines are whole. `stops.geojson` agrees: an unseen wall runs along both edges.
- The handoff no longer speaks of the arrows and the old platforms.

Unchanged:

- Water: none. The game map shows none and there is no water picture.
- Stairs: one flight in each corridor.
- Labels: the two exit names, Caedarva Mire, each on one line; the checks find both clear.

## Unsure

- Nothing on the two remarks. The game map prints each exit name on two lines; here each is on one, as before.
""")
