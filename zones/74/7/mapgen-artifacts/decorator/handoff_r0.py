import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-exits':
        e['text']="The data has no zone lines on this map: people come and go by teleporter. The map has no opening to the outside on purpose. The two teleporters to Alzadaal Undersea Ruins have that name beside them (handoff teleport-names)."
    if e['id']=='no-names':
        e['id']='teleport-names'
        e['applies_to']={'box':[760,900,1288,960]}
        e['text']="The only two labels are the names of the teleporters in the west and east chamber, Alzadaal Undersea Ruins, by N-02 (2026-12-30) and the brief's table of exits. They stand outside the chambers, as they do not fit inside. The game map prints only the zone's title. The platform in the north chamber is a place of arrival, and the data gives no other zone for the two in the great hall, so these three have no name."
    if e['id']=='teleporter-platforms':
        e['text']="The five teleporter platforms are the stencil teleporter-aht-urhgan at 20 by 20 px, smaller than its own 24 px on purpose: remark platform-stencil asks for it. It takes the place of the drawing F001 asked for. All five have the same four pillars, though the texture shows posts at three only. The game map does not draw the platforms."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator's report, map 74/7, round r0 of the run of 2026-12-31, platform stencil

## Remarks
- platform-stencil: done. The five platforms are the stencil teleporter-aht-urhgan, upright, 20 by 20 px, with their middles at (960, 928), (1088, 928), (1024, 864), (982, 1034) and (1066, 1034). All 22 old shapes are out.
- no-drop-arrows: still met. No red arrow is on the map, and the ledge line at y 1052 is as it was.

## Added, not asked for by a remark
- Two labels, "Alzadaal Undersea Ruins", beside the west and the east chamber. The style guide's N-02 (2026-12-30) wants the zone's name at a teleport to another zone, and the brief lists these two. Type door, on two lines, outside the chambers.

## As before
- Stairs in the middle corridor: five lines.
- Water: none in the data.
- Left out: fallen columns, the floor's grilles and the hanging parts of the machine. They are small, and the game map has none.

## Unsure
- Whether the editors want the two names on this map: the game map prints none, and no remark asks for them. To undo it, take teleport.west and teleport.east out of labels.json.
- The brief says the places of these two teleporters were set by hand and are not exact, about 9 px off the platforms. I took the platform in the same chamber for each.
- Small dark spots where the pale outlines of the south part meet the ledge (handoff pale-line-ends). They are in the walls, not in the decor.
""")
