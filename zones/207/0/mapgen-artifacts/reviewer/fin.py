import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="One round arena with three free-standing rocks and one tunnel that leads south to Ifrit's Cauldron. Walls, floor, exit and label agree with the data and the style guide, and the way reads at once. No findings."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['new']))
open('out/report.md','w').write("""# Review r0 of 207/0, Cloister of Flames

No findings. All 45 cells were looked at. Lint, reach, doors, drops, labels, leaders and decor-check are clear.

## Routes

- Exit Ifrit's Cauldron (J-13) to the arena (G-5), by J-13, J-12, J-11, J-10, J-9, I-8, I-7, H-6: open all the way, no line across. The rock spur at J-13 narrows the way, and the heights and the texture show the same.
- Arena to the exit, the same way back: the opening in the south-east is easy to see; the way fades out, the arrow and the name follow.
- Round the arena (E-3 to I-7): the rim is closed but for the tunnel. The three closed shapes at F-4, H-4 and F-6 are rocks about 1.9 yalms high.

## Cleared up

- H-6, I-6 (px 1040-1110, 735-810): a low mound, about 0.7 yalm, with a sliver of a hole in the floor data on its west side. People walk over it, so it has no outline.
- G-5 (px 812-861, 613-651): the hole in the floor data is flat ground; plain floor is right.
- J-13, west side past the exit: drawn narrower than the data. It lies beyond the zone line, and the handoff way-past-exit gives the reason.

## Unsure

- The passage to 207/101 at px 844,632 (G-5) is set by hand and not exact. Nothing in the data shows how people get there, and the map has no mark for it. The style guide asks for none.
- There is no game map, so whether a landmark is missing could be judged by the heights, the texture and the 3D view only.
""")
