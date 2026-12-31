# Mount Kamihr, 282/0: cartographer, round r0

There were no remarks and no findings. There is no game map either, so every shape comes from the texture and height maps, the floor data and the 3D view.

## What is drawn

- **North field** and **south field with its gorge**: natural floor, each with a closed rim. The data has no exit, so there is no opening.
- **Two inner ledges**, one on each field. Each ends where its step becomes a smooth slope.
- **Surroundings**, in pale lines: the inner edge of the cliffs round the basin, and 15 rock islands. Nobody gets onto them.

## Moved or left out on purpose

- Most traced lines lie at the bottom, 16 yalm under the fields, or are straight ends of the terrain. They are left out. The traced lines at floor height are kept, as natural lines and partly moved.
- The rim runs past the spikes and slits of the walkable data, which come from banks close to 45 degrees.
- The flat ground behind the rock at the east end of the gorge is left out. The brief lists it as floor nobody walks, but the surveyor found that it is the ground plate running on behind the rock, and the 3D view shows a closed wall there.
- The floor in the brief at 1351,1562 and 1303,1333 is the top of high rock and is left out.
- A narrow cleft in the far cliffs in the east, and one island behind the south-east cliffs, are left out.

## Checks

- `reach` lists both fields as islands. That is right on a map with no exit, and the handoff marks them as meant.
- `lint` lists four free line ends: the two ledges, and the two ends of the far cliffs in the east. All are meant.

## Unsure

1. **Water.** The rock turns dark green at exactly 0.0 yalm all over the basin, like a waterline, but the data has no water. An editor should say what one sees in the game.
2. **The way between the fields.** The data shows none.
3. **The surroundings.** With no game map, how much of the cliffs and islands to show is my choice. They are in a group of their own, `surroundings`, and easy to take out.
