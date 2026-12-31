# Dynamis - Valkurm, 39/0, round r0

This run had three new remarks and no findings. I did all three and left the rest of the drawing as it was on master.

## The remarks

| remark | what I did |
|---|---|
| l6-boats-shut (L-6) | The way north ends at a natural wall from (1461,704) by (1472,703) to (1483,703), behind the two boats that lie side by side. All floor and walls north of it are gone. |
| m10-boats-shut (M-10) | The way southeast ends at a natural wall from (1619,1302) by (1629,1303) to (1638,1302), behind the two southern boats. All floor and walls south of it are gone. |
| b8-tunnel-shut (B-8) | The tunnel is gone, with its floor, both dashed sides and its group. So are the corner of the beach and the two short ends of the cliff. A natural wall along the mangroves closes the beach, from (230,949) by (235,956) and (245,957) to (249,966). The edge of the sea keeps its course; it only has one more point, where the new wall meets it. |

## The handoff

- New entries for the three places replace k5-way, boats-l6, l11-way, boats-m10 and b8-tunnel.
- g9-palisade said that floor with paler lines lies behind the palisade. The drawing I was given had already left that out, as E-11 asks, so I corrected the text.
- island-main is gone: `reach` no longer calls the map an island.

## What I am unsure of

- **B-8.** Between the edge of the sea and the new wall lies a small piece of land without floor, and the cliff has a gap behind it. The remark asks for this. It may look unfinished until the decorator puts mangroves there.
- **The boats.** They have no lines, so the two closings look like plain dead ends unless the decorator draws the boats.
- I took it from the remarks that the three ways are shut. I cannot try it in the game.
- **Two narrow tunnel mouths**, at C-7 (364,874) and K-9 (1422,1172). They are about 4 px wide and nearly close when the lines are drawn. They are as on the approved original, so I left them.

## Checks

I looked at the preview of the whole map and of the three places. In `svgq.py finish`, lint, reach and doors are OK. It lists 9 drops without a line: all are the boats in L-6 and M-10, which are things and get none. A tenth is at the palisade in G-9, which has its line about 2 yalms off.
