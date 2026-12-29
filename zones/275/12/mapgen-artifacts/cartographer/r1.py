import json
json.dump([{"id":"F001","reply":"refused","changed":[],"text":
"The difference between the maps is real, but the 12 px here are the true width. The 18 px in walkable.geojson and the texturemap include floor that runs on behind the solid wall. "
"Evidence: (1) mg view 275 12 --at 880,860 --yaw 0 --pitch -90 --height -70 looks straight down into a corridor: the feet of the two walls are about 12.7 px (8 yalms) apart, at y 853.5 and 866, and no floor shows past them. (2) --yaw 0 --pitch -45 --height -76.25 from the same spot has the foot of the wall close to the middle of the picture, so it stands about 6 px from the centre line and not 9. (3) walkable.geojson has the wall too: at x 870 its floor is cut at y 853.2 to 853.6 and 866.0 to 866.4, and the heightmap has the wall top there, 4.4 yalms up; the strips of about 3 px outside are behind it. (4) The traced wall lines are 12 px apart in every corridor but the bent one, whose outer lines follow the floor's edge. "
"The corridor of 275/11 past the west passage (--at 770,860 --yaw 0 --pitch -90 --height -70 --of 11) measures about 13 px between its walls as well, so there the wide drawing is the one that is off; I have not looked at the corridors of the other four maps. The style guide takes shape and position from the data. "
"The game map does draw the corridors wider. If you prefer one width of 18 px for the whole zone, to match the game map and the maps already drawn, that is your decision: send it back and I widen all corridors here and keep the doorways at 12 px."}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"corridor-width","for":["decorator","reviewer"],"text":"The corridors are 12 px wide on purpose (F001). That is the space between the walls in 3D, about 8 yalms. The 18 px of the walkable floor include about 3 px behind the wall on each side. 275/11 has the same width in 3D but is drawn wider.","applies_to":{"box":[801,837,1239,1211]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read().replace("# Report, 275/12, cartographer, r0\n\nNo remarks and no findings were open.\n","""# Report, 275/12, cartographer, r1

## Findings
- F001 (corridors narrower than on the other maps): refused, drawing unchanged. In 3D the walls stand about 12.7 px apart; the 18 px of the walkable floor include floor behind the solid wall. The corridor of 275/11 past the west passage is just as wide in 3D, so the drawings differ, not the places. The corridors of the other four maps named there were not looked at.
""").replace("## Unsure\n","## Unsure\n- F001: the maps of the zone should agree. Either the others move in to 12 px, or the reviewer chooses 18 px for all, as on the game map.\n")
open('out/report.md','w').write(r)
