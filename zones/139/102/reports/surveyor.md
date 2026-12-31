# Survey of 139/102, Horlais Peak, round r0

## The trim

There is one trim, `peak`. The map is a cave under a rock ceiling, and no real floor lies over other floor.

| op | what it does | why |
|---|---|---|
| `cut` above 2 | removes the ceiling | untrimmed, 1.1 % of the floor shows |
| `notfloor`, east hall, -155.7 to -151.5 | removes nothing | tops of posts, ropes, banners and the rock shell |
| `notfloor`, side tunnel, -156.5 to -153.5 | removes nothing | outer side of the tunnel's rock shell |

I also tried cuts at 3 and 1.5. At 3 the wall still hides a strip of the side tunnel; 1.5 shows no more than 2.

## Result

The cover passes: 99.7 % visible, nothing hidden. It passed before the `notfloor` ops too, which take out 207 square map units. One patch stays unseen, at px 465,1126 (39 square map units): its ground is a see-through mesh that the picture leaves out. No trim can show it, so it is in the handoff.

## Remarks and findings

None this round.

## Unsure

- **Wall lines.** The preview has only 4 lines. The natural-line tracer gives none, with 7 of its settings tried one at a time and one pair together. I do not know why; it may be a fault in the tool. No tracing setting is saved.
- **West of the exit.** The exit to Yughott Grotto is in the middle of the way. Everything west of it may be scenery that players never walk on.
- **Straight ends in the south-west.** The geometry simply stops there, with no exit in the data.
- **Side tunnel.** The cover counts it as reached, but the face at its mouth looks too steep to walk up.
- **Look.** The brief says `world`, but the map is a cave, and the style guide (T-02) gives an arena the dungeon's look. The coordinator may want to check this.
