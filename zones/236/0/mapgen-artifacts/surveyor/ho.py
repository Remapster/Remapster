import json
A=lambda *b:{"box":list(b)}
C=["cartographer"];R=["reviewer"];B=C+R
L=[
("two-layers",B,"street shows the streets, the shops and the upper storeys; lower shows what lies under them. Only these parts of lower are its own: the ground floors of warehouses sa317 and sa320, the hall of the agency sa316 under its wooden walkway, the passage under Harbor Way, the way under the Beligen stair landing, and the floor under the loading platform. The rest of lower is the street layer cut at height 1.3: take it from street.",None),
("harbor-way-passage",B,"A vaulted passage about 3 map units wide runs north-south under Harbor Way and joins the back yard to the quay (floor -4.9, street over it at 3.3). Only lower shows it.",A(248,183,251,207)),
("beligen-underway",B,"The stair landing (height 2.1) lies over floor at -7.5 to -4. Only lower shows that floor.",A(326,224,336,231)),
("loading-platform",B,"A wooden loading platform on posts, reached by its own steps, with crates and sacks on it. The yard's floor goes on under it: see lower.",A(267.6,163.3,277.6,171.3)),
("ship-cabin",B,"Room sa315 has no door and no link to the port: it is the cabin of the airship, standing in the water. Its roof is cut off in street.",A(249.4,265.1,262.3,274.6)),
("ore-heaps",B,"Two brown heaps of ore behind a plank fence, kept because the game map draws them. They hide no floor people walk on.",A(213,145,272,169)),
("high-ground-east",B,"High ground at about 2 yalm, not floor people walk on. Kept for its edge, which the game map draws. It is cut straight along x 400, at the border of its meshes: that side is no real edge.",A(400,202,424,267)),
("cliffs",B,"The cliffs round the town are kept because the game map draws their foot. One piece is cut away over the North Gustaberg tunnel, so the gap there is no opening. Wall lines on the cliffs are not walls of the port.",A(389,175,433,200)),
("warehouse-shade",C,"The slanting edge across the ground floors of both warehouses, olive against dark, is only a change of paving and shade: no wall and no step was found there.",A(186,173,214,193)),
("removed-roofs",R,"Shapes the game map draws filled and this trim opens: the roofs of the restaurant, both warehouses, the agency and four shops. Their floors are shown instead.",None),
("removed-tents",R,"The game map draws the market tents. The tops of the five by Harbor Way (at 305,207; 312,211; 318,217; 232,206; 233,216) are cut off in street because floor lies under them; their lower parts still show the place. Of the two in Beligen Square, the west one (343,259) is cut to its frame and the east one stands.",None),
("removed-quay-post",R,"The game map draws a small post with an arm over the water at the quay's edge. The cut leaves only its foot in street.",A(283,220,291,242)),
]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":a} if a else {})) for i,f,t,a in L],open("out/handoff.json","w"),indent=1)
open("out/notes.md","w").write("""# Port Bastok, 236/0: survey, round 1

No notes and no open findings came with this round.

## Layers

- **street**: everything seen from above once the roofs are off, with the upper storeys of the two warehouses and the agency. 99.8% of its target shows.
- **lower**: floor under other floor: the warehouses' ground floors, the agency's hall, the passage under Harbor Way, the way under the Beligen stair landing and the yard under the loading platform. 99.7% of its target shows.

All floor: 99.8% visible in some layer. Every room is over 95%.

## Choices

- Roofs, porch roofs, awnings and the tops of five tents counted as floor in the data. They are marked `notfloor`, so the cut takes them off.
- The ore heaps, the cliffs round the town and the high ground east of Beligen Square are kept: the game map draws them.
- Towers, works and huts across the river are dropped: never reached, not on the game map.
- The south end of Rye Bridge past the zone line is not counted by the cover, so check it by eye after any change to the drops.

## Unsure

- The cut leaves the five market tents as open shells and the west tent in Beligen Square as a frame. The game map draws them whole.
- The cliff piece over the North Gustaberg tunnel is cut, which leaves a gap in the cliff ring.
- The slanting edge in the warehouses' ground floors looks like paving and shade. That is from the top view only.
""")
