import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean: true shapes, joined walls, every door and way to the other maps open. The long hall now has one clear one-way arrow across its west ledge and no stair lines. Only a blemish for compose is left, the square ends of the two drop lines beside the ramp."
d['new']=[]
d['changes']=[
 {"id":"F001","status":"withdrawn","why":"I was wrong. Seen from the side in 3D, from (903, 1128) looking west, the band is a smooth slope with no risers; the lines are only in its texture. F006 asked for the stair lines to go, and they are gone."},
 {"id":"F002","status":"open","why":"wall-taad7e and wall-t2388c still end square at y 1126 in map.svg. compose has not changed them."},
 {"id":"F005","status":"fixed","why":"One arrow is left. Its tail is on the west strip near (895, 1127), it crosses wall-taad7e near y 1110 at about 45 degrees, and its head stands on open floor near (938, 1082), clear of the east ledge. It now reads as a step off the ledge, not as a one-way ramp. It is no duplicate: F001 was about steps in the floor, F004 about arrows that were missing, this one about how the arrows lay."},
 {"id":"F006","status":"fixed","why":"Both stair lines are gone and the band is plain floor. The 3D views from (928, 1190) and from the side show a slope without steps, so that is right."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 275/9, Outer Ra'Kaznar [U1], after the zone review r1

F005 and F006 are fixed. F001 is withdrawn: I had taken lines in the texture for steps, and the floor there is a smooth slope. F002 (square ends of the two drop lines, low, for compose) is still open. No new findings.

What I am unsure of:

- **One arrow for two ledges.** F004, from the zone review, asked for an arrow on each ledge. Only the west one has it now, at my request in F005, because two would cross. The zone reviewer or an editor may see it otherwise.
- **Whether people can step off the strips at all.** The data here shows the drop, not that. The arrow rests on the zone review's word.
- **F-08 and lines in the texture.** The rule reads lines across the climb as stairs. Here they are only a pattern on a slope. The editors may want to add that to the rule.
""")
