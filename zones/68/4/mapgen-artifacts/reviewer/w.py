import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave is right and easy to read, and all three ways out are open. The red one-way arrow on the way north to map 5 stands as the editors' feedback asks. The floor now gets darker on the long ways down, so the old finding on the tone is settled."
d['remarks']={'decorator:way-down-arrow':'followed: rm-one-way at K 0.3 at (1056, 942), pointing north, tail at about y 947 and tip at about y 932, in the middle of the way; the red touches no wall and no ledge is drawn'}
d['coverage'].update({
'H-8':"big chamber, pillars and the mound's two banks join their walls, and the open ends taper; the faint edge at about y 973 in the north way is the first step of the height tone (H-02), no fault",
'I-8':'east side of the big chamber and the start of the south-east tunnel are closed and joined, the pillar is clear of the wall',
'H-9':'south end of the big chamber is closed, its pillar stands free; nothing to raise',
'I-9':'the tunnel bends down to the exit, gets darker with the height and fades open; the exit arrow starts past its end'})
d['changes']=[{'id':'F004','status':'fixed','why':'map.svg now has lower tone shapes (tone.L0.b-1 and b-2) beside tone.L0.b0. The colour goes from #eac883 at (1120, 1075) to #e3c27e at (1104, 1140) and #e2c07d at (1132, 1130), and the north way is #e3c27e from about y 973 on. The steps are faint but there.'}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of map 68/4, Aydeewa Subterrane, regeneration ticket #1009

No new findings. The remark way-down-arrow is followed, and F004 (one tone on the long ways down) is fixed: the floor now gets darker in the south-east tunnel and on the north way.

## Routes

- West exit to Wajaom Woodlands to the big chamber: G-8, H-8. Open all the way, by the small chamber; nothing raised.
- Big chamber to the south-east exit to Wajaom Woodlands: H-8, I-8, I-9. Open, darker towards the exit; nothing raised.
- Big chamber to map 5: H-8, H-7. Open, and the red arrow shows that it goes one way. Cleared up: the faint straight edge at about y 973 (handoff north-way-tone-edge) is a step of the height tone.
- Round the big chamber: H-8, H-9, I-8. The five pillars and the mound can be told apart; nothing raised.

The game map has the same two chambers, two ways out and two names. It closes the big chamber in the north, where the data has the way to map 5.

## What I am unsure of

- **The arrow's size.** At zoom 1 the red arrow is only about 15 px long and easy to miss. The remark asks for this size, and the way is only about 16 px wide.
- **The step itself.** It lies beyond this map's data, so I could not check its height or place. I rely on the remark, which says it was tried in the game.
- **The mound.** The walkable floor runs over both banks, so people may be able to walk up. The lines stay as settled in F002.
- **The pillars.** I see this map only and could not compare them with the zone's other maps.

lint lists two loose ends: the tapered ends of the mound's lines, where the banks run out. They are meant (handoff mound-ledge).
''')
