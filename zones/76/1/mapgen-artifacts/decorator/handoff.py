import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='platform-not-pool':
        e['text']="The round blue-green shape at (1024, 960), called a pool or basin before, is the teleporter platform. It is the stencil teleporter-aht-urhgan, upright, 20 px square instead of its own 24, as the remark platform-stencil asks. The pale blue disc is part of the stencil, not water. The game map does not draw the platform. The short step at its south side is left out, as the stencil has none."
    if e['id']=='no-labels':
        e['text']="labels.json is empty: the game map prints no name but the title, and exits.json has no exit. Teleports inside the zone have no name, so teleporter_a has none. To decide: the brief's table of exits has Alzadaal Undersea Ruins (72) at (1024, 752), set by hand, where the marker assault_seal stands. The rule of 2026-12-30 on the labels page gives a teleport to another zone that zone's name, small and pale, but a place of arrival none. The texture shows only stairs and a closed door there, no teleporter, and the data does not say which it is, so no name is placed."
        e['applies_to']={"box":[1008,736,1040,800]}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
