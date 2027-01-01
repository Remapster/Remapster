import json
d={"format":"remapster-review-delta/1",
"summary":"The four gone exits are closed at the right places and the shut buildings have lost their names, as before. The new original brought two names of ways into Dynamis along, Dynamis - Windurst and Dynamis - Windurst [D]. This map lies inside Dynamis - Windurst [D] and has neither way, so both mislead here.",
"remarks":{},
"coverage":{
"S1":"wall-24 closes the mouth of the canal way and meets ledge-1 and ledge-tcea0b; covered way, name and arrow are gone. The House of the Hero keeps its shape without its name; what the game lost is inside it.",
"S2":"Yoran-Oran's Manor: only inner walls and floor are gone in the game; the gold stays, name and leader are gone. Right.",
"S3":"Heavens Tower keeps its gold and has no name, as N-15 says. Right.",
"S4":"Zonpa-Zippa's Manor: inner walls and a step gone in the game; the gold stays, the name is gone. Right.",
"S5":"Consulate of Jeuno and Shantotto's Manor: only inner parts gone; outlines and porch stay, names and leaders are gone. Right.",
"S6":"wall-22 closes the road and meets wall-t118cc and wall-t8a6d4; nothing is drawn behind it.",
"S7":"Koru-Moru's Manor: inner walls and floor gone in the game; the gold stays, the name is gone. Right.",
"S8":"wall-tbc5ee closes the arch on the unseen wall at x 284; way, stairs inside, blue name and arrow are gone, the front steps and mounds stay. The name Dynamis - Windurst north-east of it is raised.",
"S9":"wall-23 closes the road on the unseen wall at (1329,1775) to (1353,1766) and joins wall-15 and wall-te2de4; nothing is drawn behind it.",
"whole":"Isles, bridges, water and ledges are those of the original, and the floor and texture show no other change. The Windurst Walls arrow points into the archway; the nearest name to its tip is the wrong one, Dynamis - Windurst [D]: raised with Dynamis - Windurst at C-12. The label tool's 'over water' for Windurst Walls is fine, the land there has no room. The new reach line at E-5 is 5 px beside the manor, drawn as in the original."},
"new":[{"role":"decorator","cell":"H-7/d3","box":[1068,900,1209,955],"ids":["dynamis-windurst-d","dynamis-windurst"],"severity":"medium","category":"wrong",
"title":"Two names of ways into Dynamis stand on the map of Dynamis itself",
"text":"The labels dynamis-windurst-d (Dynamis - Windurst [D], H-7, box 1068,900 to 1209,955) and dynamis-windurst (Dynamis - Windurst, box 336,1528 to 547,1556) came over from the original. Also in: C-12, D-12. There they name the ways from Windurst Walls into the two Dynamis zones (N-02). This map is Dynamis - Windurst [D], zone 296: the first is its own title, and the second names a zone that no way leads to from here. The brief's table of exits has one exit only, Windurst Walls (239) at (1031,854), and no marker for either name. The first also stands closer to the arrow in the archway than Windurst Walls does, so a player can take it for where that exit leads. Right: take both labels out of labels.json. The exit label exit.windurst-walls with its leader stays as it is, and so does North Auction House. The names came with the change of the original, but the game differs here, so this is not a change to keep."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
i=s.index('## Routes')
s="""# Review r0 of 296/0, Dynamis - Windurst [D], regeneration ticket

An alternate of 239/0. Looked at: S1 to S9, the whole map beside its original, and the finished map at zoom 2. One new finding, for the decorator: the names Dynamis - Windurst [D] (H-7) and Dynamis - Windurst (C-12) came over from the original, where they name the ways into Dynamis. Here they are wrong, as this map is Dynamis - Windurst [D] itself. F001 stays fixed: Windurst Walls has its name and arrow.

"""+s[i:]
s=s.replace("now named, with an arrow into the archway.","now named, with an arrow into the archway. The name Dynamis - Windurst [D] beside it misleads: raised.")
s=s.replace("ends at the facade, reads as closed.","ends at the facade, reads as closed. The name Dynamis - Windurst above it (C-12) promises a way that is not there: raised.")
s=s.replace("- labels: one line, Windurst Walls over water. Meant: the land by the archway has no room.","- labels: Windurst Walls over water is meant, as the land by the archway has no room. Dynamis - Windurst [D] is over water too, and is raised.")
s=s.replace("## Unsure of\n","""## Unsure of

- The 3D views named in this report are from the run of 2026-12-31; none was made again, as the closings are drawn as they were then.
- The two Dynamis names carry the note "feedback: dynamis-name", a remark on the original. That remark is not in this folder. I read it as meant for the cities only, as N-02 does.""",1)
open('out/report.md','w').write(s)
