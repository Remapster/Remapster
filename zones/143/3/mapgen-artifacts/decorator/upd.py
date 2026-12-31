p='out/handoff.json'; s=open(p,encoding='utf-8').read()
a=" The drops that stops.geojson lists along the canal get no arrow for the same reason."
assert s.count(a)==1
s=s.replace(a," stops.geojson lists no drop along the canal; its only drop is the one in the south tunnel, which has its arrow.")
open(p,'w',encoding='utf-8').write(s)
open('out/report.md','a',encoding='utf-8').write("""
## Run of 2026-12-31, round r0

- **no-river-arrow**: already met by the last run, and still so: no red arrow at the river, the name Zeruhn Mines and its leader unchanged, one-way.waughroon-south in its place.
- **Regeneration ticket**: the floorplan now has the six shut gates, the closed tunnel ends, the closed east rockfall and the paler north half of the mill gallery. None of them touches the water, the landmarks, the stairs, the red arrow or a name, so decor.svg and labels.json stay as they were.
- **Handoff**: no-arrow-at-boat no longer speaks of drops along the canal, as stops.geojson lists none there now.
- The checks still report Elevator, Zeruhn Mines, the mill and the engine block. The handoff explains each.

Unsure: at normal size the red arrow in the south tunnel is very small. The tunnel leaves no room for a larger one.
""")
