import json,sys
o=sys.argv[1]
A=["cartographer","reviewer"]
L=[]
def add(i,t,b,f=A): L.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
add("channel","The dark strip down the middle of every tunnel and both chambers is a sunk channel, about 1 yalm below the ledges on both sides (-17 against -16). The data flags it as water and leaves it out of the walkable floor; the 3D view shows dark paving and no water surface, and the game map draws the whole width as plain floor. I suggest floor from wall to wall, without water. Unsure: whether the edge of the ledges should have a line; the game map has none.",[214,260,314,330],["cartographer","decorator","reviewer"])
for n,b in enumerate([[277,257,284,261],[312,294,316,298],[266,294,271,298],[230,289,236,293],[212,310,216,314],[244,329,252,333],[277,315,284,319],[243,278,248,282]],1):
    add(f"grate-{n}","A low drain behind iron bars at the end of the tunnel; nobody passes. The tunnel ends with a wall here, as on the game map. The traced lines run round the short piece behind the bars: leave that piece out.",b)
add("niches-west","The short spurs on the chamber's north, west and east sides are niches high in the wall (north one at -8, floor at -16), not ways. The data counts parts of them as floor. The game map shows none: close the wall across them.",[258,258,270,267])
add("niches-east","The short spurs on all outer sides of this chamber are niches high in the wall, not ways. The data counts parts of them as floor. The game map shows none: close the wall across them.",[291,258,302,270])
add("arches","Thin light strokes and white gaps across the tunnels are what the cut leaves of the stone arches and their pillars. No wall crosses the way there. The tunnel walls are built and straight; their traced lines break at each pillar and can be joined.",[214,258,314,330])
add("passage-16","Stairs climb from -16 to -8 here and go on to map 167/16. The straight north edge is where the data was cut: leave it open.",[214,287,230,298],["cartographer","decorator","reviewer"])
json.dump(L,open(o+"/handoff.json","w"),indent=1)
open(o+"/report.md","w").write("""# Survey of 167/17, Bostaunieux Oubliette, r0

One trim, `tunnels`: the map has one level of floor, so one version shows it all.

- One operation: `cut` everything more than 2 yalms over the floor (vaults, arches, chamber ceilings). At 3 yalms the cover failed (97.99% of the trim, 96.43% of all floor), because small ledges in the walls lift the cut and leave pieces of the vault standing.
- Cover: passes. 99.65% of the trim's target, 98.06% of all floor (the limit is 98%). No patch of 20 square map units or more is hidden.
- Wall lines: previewed with the defaults. They follow the walls but break at the pillars. No setting changed.
- The trim removes no shape the game map draws.
- Feedback and findings: none.

## What later roles must know

In `handoff.json`: `channel`, `grate-1` to `grate-8`, `niches-west`, `niches-east`, `arches`, `passage-16`.

## Unsure

- `channel`: the data calls the middle of the tunnels water, 5607 square yalms, more than the walkable floor (4053). Neither the 3D view nor the game map shows water. I read it as floor people can step down to, but the data does not confirm that they can.
- The game map has no measured shift. By eye it lies within a few map units of the data.
- `niches-west`, `niches-east`: they stay in the floor count. I did not mark them `notfloor`, since the cover passes without it.
""")
