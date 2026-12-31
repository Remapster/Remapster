import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('arrow-slanted','basins-and-column-bases')]
h+=[
{"id":"platforms-and-column-bases","for":["reviewer"],"applies_to":{"box":[968,1024,1080,1136]},"text":"The three teleporter platforms (ids teleporter.*) and the four low three-cornered column bases (column-base.*) are not on the game map; the texture and the height map show them. The platforms are the stencil teleporter-aht-urhgan at 20 px in place of its own 24, as platform-stencil asks. Its grey-blue disc belongs to the stencil and is no water, so F001 and F003 no longer describe how they look."},
{"id":"no-arrow-at-court","for":["reviewer","cartographer"],"applies_to":{"box":[955,1065,1070,1150]},"text":"There is no one-way arrow at the ledge between the hall and the low court, on purpose: no-drop-court says nobody can drop there. The ledge line stays whole. stops.geojson has an unseen wall along the same edge."},
{"id":"remnants-named-twice","for":["reviewer"],"applies_to":{"box":[1010,950,1236,992]},"text":"Bhaflau Remnants stands on the map twice, on purpose. The large one is where the game map prints it, under the title. The small pale one (door.bhaflau-remnants) names the way to that zone at (1026, 966), as N-02 asks since 2026-12-30. It has no arrow, as the brief gives the exit no id. If one name is enough, the small one is the one to take out."}]
json.dump(h,open(p,'w'),indent=1)
