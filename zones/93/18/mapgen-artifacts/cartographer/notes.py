import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='lower-terraces':
        e['for']=['decorator','reviewer']
        e['text']=("The lower terrace in front of each shelf has its ledge now, ledge-5 to ledge-8, one shape turned by quarter turns. "
          "In the north it runs round the steep nose, (978,935) to (990,937), a drop of about 2.4 yalms, and on along the east flank to ledge-1 at (996,925). The flank is a rock face of 1.0 to 1.1 yalm in the height map and the 3D view. "
          "The free end is meant: west of (978,935) the ground is a smooth slope, the way up onto the terrace, and lint lists it as a loose end. So no red arrow is needed. "
          "The other terraces along the hall's walls, such as (948,936), (1048,948), (1034,1048) and (936,1036), are about 7 px wide at the foot of the wall and have no line of their own (W-05, low shelf). The terraces in the south chamber are slopes and steps of about 1 yalm.")
    if e['id']=='hall-objects-plain':
        e['text']=("Left as plain floor in the drawing: the lift on its plank deck in the north, see lift-deck; the open crane on its deck, (1013,1017) to (1043,1033); the spoil heap, (1020,986) to (1042,1010); the closed plank shed, (1014,941) to (1027,948); the lean-to, (941,963) to (944,975). "
          "The traced lines of the last two, wall-t32fd8 and wall-t20b6c, are left out on purpose. The game map draws none of these.")
h.append({"id":"lift-deck","for":["decorator","reviewer"],"applies_to":{"box":[973,954,1013,970]},
 "text":"For the lift of ticket-2026-12-31 (Z-01), measured in the texture and height maps: the deck is (978,955) to (1008,970), at -0.7 yalm. A ramp of planks lies at each end, lower than the deck: west (974,957) to (978,967), east (1008,957) to (1012,967). The lift itself is the middle field, (989,957) to (998,967). The floor round it is at about -1.3 to -1.6. The drawing has plain natural floor there and no fill of the paper colour; the platform is the decorator's."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","changed":["ledge-5","ledge-6","ledge-7","ledge-8"],
 "text":"Each terrace nose has a natural line now, one shape turned by quarter turns about (992,992), so the four sides are alike. It differs from the finding in one point: only one end is open. West of (978,935) the ground is a smooth slope, and the line ends there. The east flank is no smooth slope: the height map has a drop of 1.0 to 1.1 yalm within 1 to 3 px all along it, and the 3D view from (1003,945) shows a rock face up to the foot of ledge-1. So the line runs on and joins ledge-1 at (996,925) (W-05). I composed the short line with two open ends as well: it read as four loose flecks. If you judge the flank walkable, ending the line at (992,934) gives that version."}],
 open('out/replies.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Ruhotz Silvermines, map 93/18, r0 of the regeneration ticket

## What I did
- **ticket-2026-12-31, W-05, and F001:** the lower terrace in front of each of the four shelves has a ledge now, `ledge-5` to `ledge-8`. It is one shape turned by quarter turns, so the four sides are alike. It follows the steep nose, a drop of about 2.4 yalms, and runs on along one flank to the shelf's own ledge.
- **ticket-2026-12-31, Z-01, the lift:** the platform is the decorator's, and the drawing has no shape or paper fill there. The handoff `lift-deck` gives the measured deck and its two ramps.
- Everything else in the drawing is as it was.

## Left out on purpose
- The far side of each terrace has no line: it is a smooth slope, and people walk up there. `lint` lists these four free ends.
- The other terraces along the hall's walls are about 7 px wide at the foot of the wall, and W-05 gives such a low shelf no line of its own.
- The drops that `finish` still lists in the hall are at small rocks, the spoil heap, the lean-to and other objects on the floor.

## Unsure
- F001 asked for a short line with both ends open. The flank I followed drops 1.0 to 1.1 yalm, right at the limit of what people can walk up. Nobody has tried it in the game.
- The new line lies about 7 px from the shelf's ledge. It reads as a terrace at full size, but it is tight.
- I cannot see 93/2 and 93/10 from here, so I have not compared their terraces or lifts with these.
""")
