import json
b=lambda *x:{"box":list(x)}
C=["cartographer"];CR=["cartographer","reviewer"]
h=[
("stone-bridge",CR,"A stone bridge (gd_p_hasi) crosses a sunken, dark channel here. The ground trim shows the bridge, the under-bridge trim the floor and channel below it. The game map does not draw it.",b(203,316,222,325)),
("under-bridge-lines",C,"Use the under-bridge trim only inside this box. Its many short lines elsewhere are strays; the rest of the map comes from ground.",b(203,312,222,328)),
("tile-edges",C,"The long straight lines on the outer rim of the canyon blocks, all over the map, are where the ground model ends, some way behind the cliffs. They are no walls. The wall is the uneven line along the floor.",None),
("tunnels",CR,"The ways between the two canyons are covered tunnels in rock; ground removes their ceilings. The rock over their mouths, at v 208-224 and v 288-304, is cut too, so the picture is blank beside the mouths.",b(190,216,306,304)),
("tunnel-end",CR,"The tunnel from the south ends in a straight edge at v 256: a passage to 145/15 by the brief. It does not join the round chamber north of it on this map.",b(244,226,252,273)),
("tower-huts",CR,"The pale round patches in the camps are the feet of tower huts; their upper parts are removed. Two bigger huts, at (230,374) and (298,374), have floor inside that the data says people reach. The game map draws none of the huts.",None),
("palms-removed",["reviewer"],"All palm trees are removed: their crowns hide floor. The game map draws none.",None),
("dark-channels",CR,"The dark strips by the west side of three northern camps, near (204,140), (204,206) and (252,208), split off a strip of floor beyond them. They look like sunken channels; the data calls them water, the game map shows plain ground.",None),
("wall-niches",["reviewer"],"Small holes high in the canyon walls keep about 1 map unit² of hidden floor each. They are niches, not ways, and are left covered.",None)]
json.dump([dict({"id":i,"for":f,"text":t},**({"applies_to":a} if a else {})) for i,f,t,a in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 145/1 Giddeus, r0

## Trims
- **ground**: the whole map. Removed: palm trees, tunnel ceilings, and the upper parts of the tower huts. Kept whole: the open canyon with its cliffs, and the stone bridge at G-10. 99.4% of its floor shows.
- **under-bridge**: the same without the stone bridge, for the floor under its two ends. 100% of its target shows.

The cover passes: 99.5% of all floor people reach shows in a trim, and no patch of 20 map units² or more is missing.

## Remarks and findings
There were none.

## Wall lines
Default settings. The preview follows the canyon and tunnels. Straight lines at the outer rim of the ground model are strays for the cartographer.

## Unsure
- Whether the dark channels in the northern camps hold water. The data says water, the game map shows none.
- Whether the two larger huts should be drawn as rooms. They have floor inside, but the game map does not draw them.
- Whether under-bridge is worth a trim: it adds about 10 map units² of floor.
""")
