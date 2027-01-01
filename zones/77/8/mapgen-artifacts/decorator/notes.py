import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='disc-platforms':
        e['text']="The five blue discs are drawn as landmarks, not water: the data has no water there. They keep the paper colour (L-01) in this run, see disc-look-question. The plate round each keeps the floor colour, as the data has reachable floor on it. Three have large posts and a ramp, two have small posts and no ramp, as in the textures. The stencil teleporter-aht-urhgan is not used: its text names zones 72 to 76 only, and it is 24 px where these are about 80 px."
h.append({"id":"disc-look-question","for":["editor","reviewer"],"text":"ticket-2026-12-31, Z-01: are the five round platforms teleporters? Nothing in this map's data says so. Their form is that of the stencil teleporter-aht-urhgan: a square with stepped corners, a pillar at each and a round disc. If they are, the disc could have that stencil's pale blue, rm-f-crystal, here and on 77/7, in place of paper here and pond green there. If they are not, paper fits both, as there is no water in the data here. The discs here are disc-ne-disc, disc-sw-disc, disc-north-disc, disc-south-disc and disc-east-disc. 77/7 was not in reach of this session."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"Both corner columns are drawn like column-hall-2, radius 7 px: column-hall-7 at (923, 797) and column-hall-8 at (923, 1251). The second is 1 px south of the place named, on the middle of the base in the texture, and mirrors the first. Each is about 12 px clear of the walls.","changed":["column-hall-7","column-hall-8"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 77/8, round r0 of the regeneration ticket

## Remarks and findings
- **F001**, and the first part of **ticket-2026-12-31**: done. The two missing columns in the east corners of the great hall are drawn, column-hall-7 at (923, 797) and column-hall-8 at (923, 1251). The hall now has all eight.
- **ticket-2026-12-31**, Z-01, the look of the five round platforms: not changed, and asked in the handoff (disc-look-question). The data here has no water at them and does not say that they are teleporters. Their form is that of the teleporter stencil of Alzadaal and the Remnants.

Nothing else was changed.

## Left out, as before
- Labels: no file here gives a name for this map.
- Water: the data has none.
- One-way arrows: the data has no drop, only an unseen wall at the lower hall.
- Columns against a doorway wall, the low step round the dais, and the patterns of the floor.

## Unsure
- Whether the round platforms are teleporters. If so, a pale blue disc (rm-f-crystal, as in the stencil) on both 77/7 and 77/8 would give them one look. 77/7 could not be changed or compared from here.
- Whether people can get down into the lower hall. It is drawn as out of reach.
- Whether the ribbed slope in the middle corridor is stairs or a ramp. Its height changes evenly; the ribs across it decided for stairs.
- The place of the two columns in the lower hall comes from the gaps in the floor data and a 3D view, as the texture map has them cut away.
""")
