import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four findings of the zone review are put right, and nothing new turned up in the changed cells or beside them. The southeast reef reads as a part nobody can reach, the three wrecks are plain with the edges of both raised decks, and the ways into the tunnels are dashed. The map is ready for the editors."
d['new']=[]
w={"F008":"The whole outline of the southeast reef is pale, with clean joints, and so are the sides of its way north, which stays open. The spur between the reefs keeps its full line.",
"F009":"Hatches, mast dots and bowsprits are gone from all three wrecks. Hull, deck edges and stairs are left, and the stairs fit between the deck edges.",
"F010":"Each bow deck has its edge where the height map drops from about 10 to 7 yalms, open at the stairs and, on the west and south wreck, at the plank.",
"F011":"All five ways have dashed sides and stay open. 3D views up from floor-22, floor-24 and floor-25 show rock overhead."}
d['changes']=[{"id":k,"status":"fixed","why":v} for k,v in w.items()]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 54/11 (Arrapago Reef)

All 35 cells of this review looked at. The four findings F008 to F011 are fixed; no new ones.

Unsure of:

- **Southeast reef.** In the first review I took it as reached from map 54/10. The zone review found it closed at both ends. The spur on this side is plain in the height map; the rock at the other end is on 54/10, which I cannot judge from this map's pictures.
- **Ways into the tunnels.** I looked up from three of the five (floor-22, floor-24, floor-25). For floor-21 and floor-23 I go by the zone review and the cartographer.
- **Match with the other maps.** Whether wrecks, dashes and pale lines now look the same on 54/1, 54/7, 54/8 and 54/10 is for the zone review; I see this map only.
- **North reef.** The game map joins its eastern part to the south; in 3D a cliff closes it off at 1120,675. Not walked in the game.
- **Cave ramps** at ledges 12 to 15 are read from the height map, not walked.
- **Drops.** The tools still list 410 drops with no line beside walked floor. The two tallest are bowsprits. The others I judged from the cell pictures, not one by one.
""")
