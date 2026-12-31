# Jugner Forest [S], round r0

The run is for the changes on master: three new remarks, and what came in from the original (104/0). No open findings.

## New remarks
- **no-ledges-on-filled-road**: done. `ledge-314` and `ledge-315` are removed; `ledge-312` and `ledge-313` stay.
- **rock-spike-steps**: done. `ledge-326` (west) and `ledge-327` (east) run through the given points. They lie on the steps of the height map to about 1 px. The handoff asks the decorator to move `tree-43` and `tree-44` clear, or to leave them out.
- **raised-grounds-bare**: done. The floor is taken out of all four grounds in this map's own `floor-1`, and its edge runs exactly on the ledges. The four gaps were already closed in the drawing as I got it, so no line had to be added there.

## Earlier remarks
- **palisades-to-the-rock**, **southeast-bank-ledge** and **river-gaps-closed** are still drawn as asked; nothing to do.

## From the original
- What it changed is kept, except the two ledges that the first remark takes out.

## Checks
- The check of ways calls Batallia Downs [S] and the northern Vunkerl Inlet [S] unreachable, as palisades-to-the-rock expects. The other four exits are reachable. The four raised grounds no longer show as islands.
- The check of loose ends names the three open ends of the new ledges, which the remark asks for.
- The check of drops still lists drops beside walked floor with no line. I did not go through that list: this round draws only what the remarks ask for.

## Unsure
- East of the tip of the rock spike, about 1288,1292 to 1286,1304, the height map shows one more short step of over 1 yalm, within 8 px of the rock. The remark does not name it, so it has no line.
- `wall-66` at G-6: people probably get over its platform from south-west to north-east only. The handoff still asks the editor.
- Spore Hollow: the data does not say whether the name belongs to the open valley at L-6 or to the land at K-7 that is left out.
