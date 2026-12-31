import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='teleporter-platforms':
        e['text']="The raised platform in each of five rooms is the stencil teleporter-aht-urhgan at 20 px, a little under its own 24 px, as the remark platform-stencil asks. The game map does not draw it."
    if e['id'].startswith('apse-no-arrow'):
        side='west' if e['id'].endswith('west') else 'east'
        e['text']=f"The round south end of the {side} hall lies about 4.5 yalms under the hall and its balcony. No one-way arrow is drawn: stops.geojson has an unseen wall along the whole edge that stops people both ways."
h.append({"id":"apse-out-of-reach","for":["cartographer","reviewer"],"text":"reachable.geojson and stops.geojson now put the round south ends of both halls out of reach: an unseen wall runs along the balcony's edge and stops people both ways. The drawing has their walls at full strength, from when this was not known. Please check whether they should have the paler lines of F-03 (data-unreached). The east end is the same, box 1085,1340 to 1219,1402.","applies_to":{"box":[829,1340,963,1402]}})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Silver Sea Remnants, map 76/2, decorator, r0

- **platform-stencil**, done: the five teleporter platforms are now the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with their middles at the five places the remark gives. The ten old shapes are out. The new ids are `teleporter-<room>`.
- **Stairs**: unchanged, five flights of five treads.
- **Water, landmarks, labels, exits**: none. The game map shows and names none, and the brief lists no exit to another zone.
- **Round south ends**: still no arrow. The data now has an unseen wall along the edge that stops people both ways, so nobody jumps down there.

Unsure of:

- The size. At 20 px the stencil's painted edge is about 19 px across, and its disc about 10.5 px; in the texture the platform is about 20 px and the disc 12. At 22 px the disc would be nearer, but the remark says about 20.
- The round south ends count as out of reach now, but their walls are drawn at full strength. That is the cartographer's to decide; it is in the handoff.
- The low plinths with columns in the large halls are left out, as on the game map.
""")
