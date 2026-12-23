import json
A=["cartographer","reviewer"]
def e(i,t,b,f=A): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("ways-under-highland","Both ways between the plateau and the west hall run under the high ground. The game map draws only their mouths on the plateau and the high ground above. The trim cuts the high ground away in boxes along the ways, so the ways show whole as floor. The straight edges and empty strips beside the ways are edges of those boxes, not walls or drops.",[164,227,224,296]),
e("corner-box","The empty strip at the south-west corner of the plateau is the edge of a cut too: the cliff hangs over the floor there. Only the foot of the cliff, where the wall line runs, is real.",[138,250,157,262.5]),
e("highland","The high ground round the plateau (about 38 to 44 yalms, the plateau is at about 21) is land nobody reaches. The game map draws its outline with hatching, so the trim keeps it. Its outer edge follows the cliff up to the next height (about 56 to 65 yalms), which shows best in the height map; the wall lines do not trace it. The square outer edges of the terrain are only the end of the data.",[96,174,240,320]),
e("highland-gaps","Where a way is cut free, the edge of the high ground above it is missing in the pictures. The game map draws that ground unbroken, between the ways and south of them. In the square at 176,272 to 208,304 the data has no ground at all.",[164,227,224,304]),
e("crystal-walls","The pale bands are tall walls of crystal (cry_line02_h, cry_line03_h). The game map draws them as pale lens shapes: one across the west hall, one across the east hall, two in the high ground north of the plateau. The trim keeps them whole. The one in the west hall hides 1.5 square map units of walkable floor at its foot, near 242,250 to 248,254; the floor runs on to the foot of the crystal.",[240,244,343,290]),
e("floor-behind-crystal","The strips of floor north of the crystal in both halls are floor players cannot reach, at the height of the hall. They show in the pictures. The wall lines there are broken and leave out the rock wall at the back.",[240,244,343,290]),
e("exit-open","The wall lines close the east end of the way at 410,280. That is the exit to Qufim Island and must be open.",[402,276,412,284]),
e("natural-ground","All the ground is snow and rock and nothing is built, though the wall lines in my preview have the class for built walls.",[96,174,412,320]),
e("removed-by-trim","The trim removes the rock roofs of the halls and of the ways east, and strips of high ground over the two ways and at the south-west corner. The game map draws the high ground there; it goes because walkable floor lies under it. The four patches the cover lists as crossing from ground to ground are this same high ground, not bridges.",[138,227,411,316],["reviewer","cartographer"]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 127/0 Behemoth's Dominion, round r0

There is one trim, `field`, because all walkable floor is on one level and none lies over other floor. The cover passes: 99.7 % of the floor shows.

## What is removed, and why

- The rock roof of the two halls and of the ways east to the exit.
- The high ground over the two ways between the plateau and the west hall, in boxes along the ways.
- The edge of the cliff over the south-west corner of the plateau. Without this cut the wall line had a gap there.

Each cut takes what is more than 3 yalms over the floor.

## What stays, and why

- The high ground round the plateau. Nobody reaches it, but the game map draws it, and the height map shows the same outlines. One cut over the whole map gave 100 % cover but took all of it away.
- The four walls of crystal, which the game map draws as pale lens shapes. The one in the west hall hides 1.5 square map units of floor.

The four patches in the cover's list "Floor no picture shows" that cross from ground to ground are high ground over the ways, not bridges. The other patches are roofs and hilltops.

There were no remarks and no findings. The wall lines use the default settings.

## Unsure

- Whether the editors want the high ground drawn, and how it should meet the ways that run under it. The game map shows the high ground and leaves the ways out.
- Whether the strips of floor behind the crystal should be drawn as floor. Players cannot reach them.
""")
