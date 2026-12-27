import json
C,D,R="cartographer","decorator","reviewer"
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
h("two-trims",[C,R],"The trims mine and gallery are the same mine and differ only in the mill chamber: mine shows its lower floor (about 16 yalm), gallery the upper way over it (about 31 to 33 yalm), as the game map draws it. In mine the two climbing tunnels break off at the chamber; that is the trim, not a wall: take them from gallery, where they run on into the gallery.",[262,204,299,240]),
h("gallery-over-tunnel",[C,R],"The gallery's northern arc crosses over the tunnel that comes from the hall and opens into the chamber below it (tunnel floor about 16, arc about 27 to 33 yalm). The two do not meet: arc solid, tunnel walls under it hidden.",[275,204,286,212]),
h("mill",[C,D,R],"The brick and iron thing in the middle is a refining machine, about 2 by 5 map units. It stands on the lower floor and rises to 34 yalm, past the gallery. Nobody walks on it, its roof is marked as not floor. It is whole in gallery; mine cuts it off near the floor, so only its foot, boxes and a conveyor show there, with a small hole in the floor at 279.5, 216.5. The game map draws its outline.",[278,215,281.2,220.2]),
h("gratings",[C,R],"Iron gratings beside the machine: the one west of it, at 23.5 yalm, lies between the two floors and runs partly under the gallery (4 square map units stay hidden there). I found no stair to it. The ones at gallery height, about 32 yalm, are floor of the gallery.",[275,214,283,219.5]),
h("channel-is-water",[C,D,R],"The black channel through the mill chamber is water in the data (about 12 yalm, 4 below the banks), and the game map paints it green at 277 to 282, 222 to 237. The brief's 'no water: plain ground' is wrong there. It goes on north round the lower floor and under the gallery. The black stubs at 273, 211 and 280, 241 are where it runs into the rock: no floor and no way for people.",[272.5,209,286,243]),
h("rock-heap",[C,D,R],"The dark shape in the hall is a solid heap of rock, up to 6 yalm high. The game map draws it as a closed outline, but the wall lines have none: draw it from the texture. The ground inside the heap is marked as not floor; that is the one patch the cover lists as shown by no picture.",[258,186,270.5,196.6]),
h("narrow-spots",[C,R],"At 312, 194 and 328, 210 the tunnel shrinks to a low hole under a rock lip (about 3.5 yalm high) with boulders in it. The lip hides a little floor and shows as a pale bar in the heights: it is no bridge or wall across. The game map breaks the tunnel at both spots. From the data I cannot tell whether people get through.",[310,192,330,212]),
h("cut-ends",[C,D,R],"Straight ends of floor that are passages, not walls: 224, 200 (west, to 143/1), 296, 208 (to 143/1) and the gallery's south tip at 280, 224 (to 143/3, through a gate in the rock). The game map draws a chamber behind each of the first two; that floor belongs to 143/1.",[223,198,298,225]),
h("lift-removed",[C,D,R],"I removed the railing of the zone's lift at 279.6, 263. No floor of this map lies round it and the game map draws nothing there. The brief lists it as the lift passage to 143/1 and 143/3; no way on this map leads to it.",[278,261.5,281.2,264.2]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Palborough Mines, 143/2: surveyor, r0

## Trims

- **mine**: all tunnels and chambers with the rock ceilings off (cut 2 yalm over the floor), and the lower floor of the mill chamber. 99.2% of its target shows.
- **gallery**: the same, but with the upper way round the mill over that lower floor, as the game map draws it. 99.0% of its target shows.

Two trims are needed because the gallery lies some 15 yalm over the chamber's lower floor. Both show the whole mine, so that the wall lines outside the chamber agree. The cover passes: 98.5% of all floor shows in a trim.

## Not floor

- The roof and ledges of the refining machine.
- The ground inside the solid rock heap in the hall (five small boxes that follow its shape). This is the only patch the cover lists as shown by no picture.
- The lift's railing at 279.6, 263, which is also removed: nothing of this map is round it.

## Remarks and findings

None this round.

## Unsure

- `lift-removed`: the brief calls that spot a passage. I found no way to it on this map.
- `narrow-spots`: whether people get through the two low, boulder-strewn holes in the east. The game map breaks the tunnel there.
- `gratings`: whether anyone reaches the grating at 23.5 yalm. It still counts as floor.
- `channel-is-water`: the brief says plain ground, the game map paints part of it green. I take it as water.
""")
