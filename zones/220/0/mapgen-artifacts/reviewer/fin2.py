import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The two side flights down to the Lower Deck show on the map now and sit cleanly inside the dashed rail. The wide flight that leads to them is drawn in decor.svg, but compose leaves it out of the finished map, so the way down is still shown only in part. Nothing else changed; floor-1 still crosses itself, unseen."
d['new']=[{"role":"compose","cell":"H-12/c1","box":[974,1432,1076,1563],"ids":["stair.cabin.%d"%y for y in range(1435,1556,6)],"severity":"medium","category":"missing","title":"compose leaves out the wide flight in the cabin",
"text":"decor.svg has 21 stair lines for the wide flight from the cabin down to the landing (stair.cabin.1435 to stair.cabin.1555), and map.svg has none of them. The two side flights beside the landing do show, so a player sees two short stairs that nothing leads to. The likely reason, inferred from the result, is the rule that no flight is drawn wholly inside a room (F-08): these lines lie wholly inside the outline of the wheelhouse, floor-6. But the wheelhouse is at 11.2, one storey above, and the flight belongs to the cabin at 7.2 and leads out of it to the Lower Deck (220/101). Right: the flight shows, thin and faint like the side flights, between the dashed rails of wall-t2e6bb. For the editors: may a flight under another level's room be drawn when it leads to another map? If not, F-08 needs a word on it. Also in: H-11."}]
d['changes']=[
{"id":"F001","status":"open","why":"The cartographer did not run since; floor-1 still has the points (1025,1152), (923,1230), (935,1197), (957,1171), (986,1156), (923,1332) in that order. It still does not show on the finished map."},
{"id":"F002","status":"fixed","why":"The decorator's part is done: all three flights are in decor.svg at the right place, the landing is plain, and both side flights show on the finished map. The wide flight does not show, because compose leaves it out. The decorator can do nothing more about that, so that part goes on as a new finding for compose, 'compose leaves out the wide flight in the cabin'."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review of 220/0 after the zone review

The decorator drew the stairs down to the Lower Deck. The two side flights show on the finished map; the wide flight between cabin and landing does not, as compose leaves it out. F002 is closed for the decorator, and the rest is a new medium finding for compose.

What I am unsure of:

- **Why compose drops the wide flight.** I infer it from the result: the lines lie wholly inside the wheelhouse outline, and F-08 leaves out flights wholly inside a room. I have not seen compose's own reason. The editors have to say whether this flight may be drawn.
- **My first review.** I saw that the stairwell showed no stairs and raised no finding, only a note in the report. The zone review raised it as F002, and I agree with it: the flight leads out of the cabin.
- **Match with 220/101.** That map is not in my folder, so I could not compare the side flights with the ones drawn there.
- **Title.** The banner reads "FERRY". title.json is not in my folder, so someone should still check it against master.

F001 (low) is still open: the outline of floor-1 crosses itself under the wheelhouse, unseen on the finished map.
""")
