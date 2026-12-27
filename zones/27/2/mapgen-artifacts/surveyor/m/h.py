import json
B=lambda *b:{"box":list(b)}
C=["cartographer","reviewer"]; r=[]
def a(i,f,t,b=None):
    e={"id":i,"for":f,"text":t}
    if b: e["applies_to"]=b
    r.append(e)
a("nothing-of-gamemap-removed",["reviewer"],"The trim removes only ceilings, upper walls, lintels and arch tops. No shape the game map draws is gone.")
a("floor-the-gamemap-omits",C,"The data has walked floor the game map does not draw, and the trim shows it: the small room at C-8 with its tunnel down to the hall at C-9; the tunnels at 6 yalm from G-6 by the room at I-5 to the halls at I-6 and K-5; the hall at K-4/K-5 with the sewer north of it up to J-2; and the two short tunnels at G-10 and K-10 that lead to map 27/1.")
a("ladder-doorways",C,"Six doorways join a hall at 0 yalm to a tunnel at 6 yalm by a ladder, at map units (224,192), (289,193), (97,289), (353,159), (223,319) and (353,319). The way is open there: a drop with a ladder, no wall across. The lintels over them are cut away.")
a("hall-pits",C,"The dark eight-sided and half-round areas in the halls are pits, about 6 yalm deep, and the data says nobody reaches their bottom. The two long pits of each large hall have a bridge of plain floor between them. Drains lead from the pits under the hall floor; their lines are kept out with city_deepest_line_yalm 5.")
a("wall-outlets",C,"The short stubs on the outside of the halls and of the small rooms are water outlets high in the wall, about 8.4 yalm up in the halls and 2 to 8 in the small rooms. No stair or ladder was seen to them. They are marked as not floor, though walkable.geojson and the brief list them (P39 to P58). Dark stains on the hall floor lie below them. Slivers of two of them stay in the picture at (184,229) and (184,325).")
a("brief-upper-pieces",C,"None of the pieces the brief lists on levels 1 and 2 is a bridge or floor to draw, also those with 'crosses the floor: yes'. They are outlets, arch tops, capitals and ceiling ribs.")
a("sewer-channels",["cartographer","decorator","reviewer"],"In the sewer tunnels a channel, its bed 1 yalm lower, runs between two walkways. The data calls it water, the game map shows plain ground, and in the 3D views the bed looks dry. The data also says the bed is not reached, but it is one step down from the walkways. The trim shows it; whether it is drawn as water is open.")
a("stubs-at-8",C,"The narrow stubs at (108,256), (147,256) and (428,256), up a few steps behind the small rooms, are walked floor. The one at C-8 has a shaft going up to about 26 yalm. They look like ways to other maps, but the brief lists no passage there.")
json.dump(r,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 27/2, Phomiuna Aqueducts, round r0

One trim, `aqueduct`: no walked floor lies over other walked floor, so one picture shows all.

- **Removed:** everything more than 3 yalms over the floor (one `cut`): the ceilings, upper walls and lintels.
- **Marked as not floor** (`notfloor`): tops of lintels, arches and pillar capitals, ribs under the sewer ceilings, and the water outlets high in the walls. Those tops held the cut up, so that arches lay across the mouths of the halls. They are gone now.
- **Wall lines:** `city_deepest_line_yalm` 5 instead of 8. It takes away the lines of drains under the hall floors, and nothing else that I saw.
- **Cover:** passes, 99.9 % of the target and 99.8 % of all reached floor. No patch of 20 square map units or more is missing.
- **Remarks and findings:** none this round.

## Unsure

- The outlets in the hall walls, 8.4 yalm up, count as walkable in the data. I saw no way up from this map and did not look for one from another map.
- The two `notfloor` boxes over the whole map (3.4 to 5.4 and over 9 yalms) take out about 970 square map units. Counted by area, it lies in small amounts all over the map, as arch tops and capitals would. I did not look at each piece.
- Whether the sewer channels hold water: the data says yes, the game map shows none.
- Where the three stubs at row 8 lead.
""")
