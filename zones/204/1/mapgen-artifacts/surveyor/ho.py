import json
A=["cartographer","reviewer"]
L=[
("one-trim",A,"One trim, halls, shows the whole map. Level 1 in the data is no storey: apart from the two stairs in the eastern rooms it is ledges, arch tops and pillar feet on the walls and the top of the fountain, 2 to 6 yalms over the floor. Draw no upper floor or bridge for them. That goes for the pieces the brief lists as level 1, except P13 and P14.",[160,180,372,395]),
("stairs-north-east",A,"P14 is the top of the stairs from the room (floor 24) up to the exit corridor (floor 28.5). The narrow red strips in the cover are the room's floor inside the stair block, which nobody can reach. The game map draws the stairs as a small slot in the round room.",[334,205,342,211]),
("stairs-south-east",A,"P13, the same stairs in the southern of the two rooms.",[334,285,342,291]),
("ramp-lines",["cartographer"],"The preview has few or broken wall lines along the ramps between the heights 16, 24 and 32. The corridor goes on there with a wall on both sides: take its edge from the picture. The other ramps are at (273-287, 181-192), (277-289, 256-267), (289-304, 308-315), (210-220, 320-331) and (181-188, 352-368).",[280,244,296,252]),
("wall-teeth",["cartographer"],"The even teeth along corridors and round halls are ribs and niches of the leaning walls. The game map draws the corridors with plain sides.",[160,180,372,395]),
("sunken-arms",["cartographer","decorator","reviewer"],"Eight short arms at the corners of the halls lie about 4 yalms under the floor, very dark in the picture. The data has them as floor that is not joined to the rest, each with a small patch of water. The game map fills seven of them green, as water. The eighth, here, is in the data but not on the game map.",[196,212,205,221]),
("fountain",["cartographer","decorator","reviewer"],"The fountain of the great hall: a ring with four points and a small spout in the middle, kept in the trim. The game map draws it with a green ring. The brief lists no water here.",[243,243,253,253]),
("small-rooms",A,"Twelve small rooms behind doors, in three groups of four, here and at (178-190, 265-279) and (242-254, 281-295). Their door arches are cut away; the door widths are in the brief.",[213,258,223,270]),
("exit-corridors",A,"The data has corridors past the eastern rooms to the exits, here, at (343-370, 287-301) and at (347-367, 244-253). The game map stops at the stair rooms and shows only a notch at the middle one. They are walkable floor of this map and stay in the trim.",[343,199,363,210]),
("removed-shapes",["reviewer"],"The trim removes ceilings, the upper leaning walls, pillars and door arches. I found no shape the game map draws that is missing from the trim.",[160,180,372,395]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in L],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, map 204/1 (Fei'Yin), r0

## The trim
One trim, `halls`. Ways do not cross over each other on this map, so one picture shows all the floor.

- Everything more than 1.5 yalms over the floor is cut: ceilings and the leaning walls that hid the corridor edges. At 3 yalms the cover was 93%.
- The spout and ring of the fountain in the great hall are kept, since the game map draws the fountain.
- Six height bands mark ledges, arch tops and pillar feet on the walls as not floor. They lie over 3 yalms above the floor, and are 487 square map units in all.

## Cover
Passes: 99.3% of the trim's target, 98.4% of the whole floor. "Floor no picture shows" lists nothing.
Similar ledges along the ramps are not marked, because their heights overlap with real floor there. They are 0.9% of the floor and are in no trim's target.

## Remarks and findings
None in this round.

## Unsure
- That nobody can get onto the wall ledges is judged from their height and place, not proven.
- The eighth sunken arm at (200, 216) is in the data, but the game map does not draw it.
- The game map does not draw the corridors to the eastern exits. They are walkable, so they stay.
- Wall lines are thin or broken along the ramps in the preview. I did not try other tracing settings.
""")
