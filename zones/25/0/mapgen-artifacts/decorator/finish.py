import json
H=json.load(open('out/handoff.json'))
new=[
{"id":"rope-bridge","for":["reviewer","cartographer"],"meant":True,"applies_to":{"box":[1212,1084,1286,1130]},
 "text":"The broken rope bridge over the pit at J-9 is drawn from the texture. Its deck crosses the line of the pit on purpose and nobody can walk on it. The hand-made fill ravine-ground is gone, so the brown of compose shows."},
{"id":"riverne-names","for":["reviewer"],"meant":True,"applies_to":{"box":[90,755,600,955]},
 "text":"The two Riverne names stand on the open sea with one arrow for both, as riverne-exit-names asks. The label check reports them as over water, and the lower one as far from its place without a leader. Both are meant."},
{"id":"high-hills","for":["reviewer"],"applies_to":{"box":[480,480,1620,1620]},
 "text":"65 high hills stand in place of the 126 pointed signs, as high-hills asks. The spots come from the game map. Five moved 25 to 39 px to keep clear of walls, ways and names. In the pocket at (1216,1380) and south of the pool at (765,664) the game map draws a hill, but none stands there."},
{"id":"teleport-names","for":["reviewer"],"applies_to":{"box":[730,585,925,960]},
 "text":"Escha - Ru'Aun and Qufim Island are new: N-02 asks for the zone's name beside a teleport to another zone, and the brief lists both. No remark asks for them. Escha - Ru'Aun has a leader over the river, since the valley is too narrow for the name."},
{"id":"banner","for":["reviewer"],"applies_to":{"box":[1400,323,1824,709]},
 "text":"The banner of Tavnazia stands at full size (N-16). It is the second place of svgq.py banner, 21 px farther from the gates than the first, so that it does not crowd the name Sacrarium. Its worn, faded look is the stencil's own."}]
ids={n['id'] for n in new}
json.dump([h for h in H if h['id'] not in ids]+new,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 25/0, r0

## This round

- **high-hills**: done. All 111 pointed hills and 15 mountains are gone. 65 high hills, the three variants mixed, stand where the game map draws its round hills, clear of walls, dashed ways, names and arrows. They are about 72 to 106 px wide. The trees and the waterfall are unchanged.
- **riverne-exit-names**: done. "Riverne - Site #A01" and "Riverne - Site #B01" stand on the sea below the headland, each on one line, with one arrow west from the tip of the ledge.
- **The nation's banner** (N-16): the banner of Tavnazia stands at full size in the north-east, at (1400, 323) to (1824, 709). There was no small label of that name to take out.
- **Teleport names** (N-02), which no remark asked for: "Qufim Island" by the swirling vortex, and "Escha - Ru'Aun" by the undulating confluence, with a leader.
- **From the cartographer's handoff**: the hand-made fill of the ravine is out, so the pit is brown with the rope bridge on top. The sea follows the new coast at E-11.

There were no findings to answer. The other names and exits are as they were.

## Unsure

- The remark gives about 60 to 90 px for a hill. The two wide variants are up to about 106 px in their own size, and I made them no more than 10 % smaller (L-07), so some are wider than 90 px.
- The pocket at (1216, 1380) and the ground south of the pool at (765, 664) have no hill, though the game map draws one at each.
- The leader of Escha - Ru'Aun crosses the river. No place without a leader was free, unless a tree moves.
- The label check still names three labels: the two Riverne names, over water as asked, and Sea of Zafmlug, of which only the empty corner of the box lies over the shore.
- I drew no red arrows: the four drops in the data are 4 to 7 px long and have a way back up. The drop at D-6 is the Riverne exit.
- I did not search the slopes for stairs again.
- The preview shows no title or compass, so I could not see how they make way for the banner.
- The sea north of (586, 396) and south of (1634, 1853) has no shore in the data; it ends there in the fade.
""")
