import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The new ledge lines of both remarks lie on the edges the heights show, and the three ways changed on master kept their solid sides. Every way and door is open, bridges and terraces are unchanged and right, and there are no findings."
d['remarks']={"cartographer:cave-room-ledge-i9":"followed: ledge-76 runs from the wall corner at (1173, 1172) to (1177, 1187) on the sheer step, and the slope south of it is open",
"cartographer:terrace-banks":"followed: ledge-71 to ledge-75 lie on the bank edges in the three places, with gaps only at the smooth slopes near (930, 914), (935, 979) and (1043, 985)"}
c=d['coverage']
c['H-6']="north tunnel and its bay follow the data; the bank in the bay is a shelf along the wall, about 10 px wide, so no line (W-05)"
c['G-7']="terraces, small bridges and cave as in the heights; ledge-71 lies on the bank edge; west of (926, 945) the bank is about 10 px wide and rightly goes on without a line"
c['I-9']="ledge-76 stands on the sheer step and leaves the slope south of it open; its free end is meant; tunnels follow the data"
d['new']=[];d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 66/4, regeneration ticket

No findings. Both changed remarks are followed, and the change made on master is still there.

- **cave-room-ledge-i9:** ledge-76 lies on the sheer step; the way round to the south is open.
- **terrace-banks:** ledge-71 to ledge-75 lie on the edges in the height map. The gaps are where the ground slopes smoothly.
- **Change on master:** floor-2, floor-3 and floor-4 (to 66/3, 66/6 and 66/5) have solid sides.

## Routes

I walked these on the finished map, from way to way:

- 66/1 to the camp: F-8, G-8. Clear; the small bridges lead on along the terraces.
- 66/3 to the camp: G-6, G-7. Clear, through the cave onto the west terrace.
- 66/6 to the camp: I-6, H-6, H-7. Clear.
- 66/2 (south) to the camp: H-10, H-9, H-8. Clear; the side way to G-9 ends in a closed cave.
- 66/5 to the camp: J-7, J-8, I-8, I-7. Clear, through the east tunnel.
- 66/2 (south-east) to the camp: J-10, J-9, I-9, then north by I-8 and I-7, or west by H-9 to the terrace in H-8. ledge-76 in I-9 could look like half a wall; the heights show a step there, and the way round is open.
- Camp floor to the terraces: the ramp in H-7, the gap between the two tapering ledges. Clear.
- Dead ends: the north-east tunnel (I-7) and the hut cave (I-8) are closed, as in the data and on the game map.

## What I am unsure of

- **Sides of the ways.** Three ways are solid and three dashed (to 66/1 and both to 66/2), though all six are tunnels with a door. E-02 now asks for solid sides in caves, and dashes only under a gate, a building or an upper floor. I raised nothing: the solid ones are a wanted change, and the dashed ones were settled with F004. An editor may want all six alike.
- **End of ledge-71.** It stops at (926, 945), as the remark has it, but the 2 yalm edge goes on west to about (900, 929). The bank is about 10 px wide there, right at the limit of W-05.
- **Banks in the caves.** They have no line. In the seven caves I measured (all but I-8), the steps over 1 yalm lie mostly within 10 px of the wall, so I agree with the cartographer.
- **Trees.** The five conifers stand 12 to 19 px from their real trunks (settled with F005). I cannot compare their size with 66/9 from here.
- **West tunnel.** The brief lists stairs to 66/1; earlier sessions saw no steps in this map's heights, and I did not measure there again.
""")
