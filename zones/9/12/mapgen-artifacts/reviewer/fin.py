import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is complete and reads well: lift rooms, halls, side rooms, both stairs and the corridor match the floor data, and the one exit is open and named. Walls join and no wall closes a way. Only a blemish is left: the round walls of the lift rooms look angular."
c=d['coverage']
c['H-7']="both lift rooms: ring, walkway and landing join and lead south; round walls angular (see finding). Door _i9m flagged narrow is fine: 16 px is the full width of the walkway"
c['I-7']="east half of the east lift room: walls join, shaft left without floor, round wall angular (see finding). Door _i9k flagged narrow is fine: 16 px is the full width of the walkway"
c['H-8']="two rooms and the hall, walls join. Openings at (1056,965) and (1082,992) kept: brick stands there in 3D, but also at (966,992), which the game's map opens, and the floor runs through"
c['H-11']="corridor walls end at the zone line and fade out, arrow follows the way on, clean"
c['I-11']="east side of the exit, fades like the west side; the turn past the zone line is rightly left out"
d['new']=[{"agent":"cartographer","cell":"H-7/b1","box":[903,839,1145,953],"ids":["wall-1","wall-2"],"severity":"low","category":"design",
"title":"The round walls of the lift rooms look angular",
"text":"wall-1 and wall-2 are drawn as straight pieces of 11 to 15 px, so both big circles show corners all the way round. The game's map draws them as smooth circles. Right: a smooth arc of radius about 57 px round (960, 896) and round (1088, 896) in place of the short pieces, still meeting the landing at (1000, 937) and (1048, 937) and the walkway's foot at (952, 952) and (1096, 952). Leave the walls of the landing as they are. Also in: G-7, I-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 9/12

- Not proved: whether a player can pass the openings at (1056, 965) and (1082, 992). In 3D plain brick fills both, and the game's map draws them closed. The same brick stands at (966, 992), which the game's map opens, there is a carved door frame on the stairs side of (1082, 992), and the walkable floor runs through all three. I left them open; someone should try them in the game.
- The one-way drops at the two square holes were seen in 3D (a raised kerb round an open shaft), not tried in the game.
- The exit reads Beaucedine Glacier, as the game's map prints it. The data's spelling, Beaucidine, should be put right at its source.
""")
