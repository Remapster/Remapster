import json
d={"format":"remapster-review-delta/1",
"summary":"The red gallery arrow is out as the editors asked, its ledge stays, and the zone's own changes (west walkway, tower deck with bridge, closed low ways) are drawn as the last run left them. One thing is missing: the three spurs of the round deck are open jump-off points and have no red arrow.",
"remarks":{"decorator:no-gallery-arrow":"followed: drop.gallery is gone, nothing takes its place, and ledge-tfb2bf runs on unbroken"},
"coverage":{
"S1":"West walkway and its chamber fit the heights and texture; the low way west is closed at x 960 with dashed sides under the gallery. Door _2rj is open; _2rz is an object inside the chamber and needs no opening.",
"S2":"No arrow at the south gallery any more, ledge whole. Deck, bridge and tower foot fit the 3D view; the low way north is closed at y 896. The three spurs lack their one-way arrows, raised.",
"S3":"The way north of y 896 is left out: the zone has nothing there (F003). Only paper, as it should be.",
"whole":"Beside the original only the listed changes show, and the two missing bulges at I-8 that the handoff names. Garden, palms, pond and the way east to 99/1 and 99/2 are the same. No exit to another zone, so no names."},
"new":[{"role":"decorator","cell":"H-8/b2","box":[1012,948,1064,1036],"ids":["floor-9","wall-t4b47d"],
"severity":"medium","category":"missing",
"title":"The three spurs of the round deck lack their red one-way arrows",
"text":"stops.geojson has a drop of 21 yalm, with no way back, across the end of each spur: west (1018, 992), north (1056, 954) and south (1056, 1030). Unseen walls run along the deck's rim and the bridge, but none across these three ends. The 3D view of all three shows an open end between two rows of spikes. On the map each spur is a dead end without a reason, and E-09 asks for a red arrow at such a drop. The remark no-gallery-arrow does not cover this: it is about the south gallery, where an unseen wall stops people. Right is one rm-one-way across the end line of each spur, pointing outwards: west at (1016, 992), north at (1056, 953), south at (1056, 1031), with K about 0.3 so that the tail fits the spur and the west head stays clear of the gallery's edge at x 992. The end lines stay. Nobody has tried these drops in the game; say so in the handoff. Also in: H-7/d4, H-8/d3."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 99/6, regeneration ticket #441

One new finding, medium, for the decorator: the three spurs of the round deck lack their red one-way arrows. The remark no-gallery-arrow is followed: the arrow is gone and the ledge stays.

## The ticket's arrow change (#334)

The map has no red arrow now, so there is nothing on it that could show the new glow, the faded wall line or the longer two-way tail. If the spurs get their arrows, check it on those.

## Routes

- Passage to 99/1 and 99/2 (I-8/c4) to the gallery, round by I-8, I-7 and H-7 to H-8: clear.
- Gallery (H-8/a2) by the west walkway to the chamber (G-8): clear, the chamber is a plain dead end.
- Gallery (I-8/b2) over the bridge to the round deck (H-8): clear. The three spurs end without a reason: raised.
- Passage (I-8/c4) by the dashed way under the gallery to the garden (I-8/a3): clear.
- Garden to the low way west (H-7/a4) and the low way north (I-7/b3): both end at a wall, as the zone has nothing beyond.

## Unsure

- **The spurs (H-8).** The data and the 3D view show three open ends. Nobody has tried in the game whether people can drop there. If a try shows that they cannot, the arrows have to go.
- **The low way north (I-7).** The game map draws a way going on past y 896. The zone has nothing there, so it is closed on purpose (F003).
- **The tower deck (H-8).** The game map shows only the low island. The deck and bridge rest on the data and the 3D view.
- **The drops check** lists 8 drops with no line that the original does not have. The three at 16 yalm lie where the pictures of the upper and lower floor meet under the gallery, whose edge is drawn. The low ones are at the walls of the corner towers and by a palm. I judged them from the maps, not each in 3D.
""")
