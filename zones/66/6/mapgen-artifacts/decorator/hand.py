import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
  if e['id']=='no-one-way-arrows':
    e['text']="The terrace ledges have no red arrows on purpose (E-09): a ledge in a hall has none where a ramp in the same hall leads back up, and each of the three halls has one. All drops in stops.geojson lie inside the halls and have way_back true; it lists none in the tunnels or their chambers."
  if e['id']=='trees-moved':
    e['text']+=" Measured against the floorplan with the 26 new bridge edges, they keep about 2.5 to 7 px from every line."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator's report, map 66/6, r0 of the regeneration run

## The ticket

The ticket asks the cartographer to close the 26 small bridges towards the hall. The floorplan I got has these lines, and in the preview each joins the two ledge ends. They touch nothing of mine, so `decor.svg` and `labels.json` are unchanged.

## Checked

- The five conifers keep about 2.5 to 7 px from every line, the new bridge edges included. tree-3 is the closest, at 2.5 px.
- No red arrows on the terrace ledges. The style guide now settles this (E-09): each hall has a ramp back up. The drops in the data all lie inside the halls. The handoff says so now.
- No labels: the game map prints no names and the brief lists no exits.
- There are no open findings or remarks for me.

## Unsure of

- tree-3 stands 30 px from its trunk; the hall is too narrow there for less.
- I have only 66/6 here, so I could not compare the trees or the bridges with the other maps of the zone.
""")
