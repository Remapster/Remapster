# Review r0 of 254/0, Abyssea - Grauberg

No findings. All 12 spots and the whole map were compared with the original, and each listed place with the data and the game map.

## The two remarks

- **stream-drops**: followed. The three arrows are at (954, 790), (753, 1316) and (731, 1460), with the directions and sizes asked for. The simulated drops in `stops.geojson` lie at the same three places and fall the same way.
- **gates-of-the-original**: followed. I looked at each way in the 3D view, from the ground in front of its end. At J-4, L-4 and C-14 stands a closed cliff, with no gate; the height map has no ground at the places of the original's gates. The gate lines are left out.

## Routes

- Large south field (G-11) to the northeast fields (J-5, L-5), by J-10, I-9, I-8, J-7: open all the way, no trace of the guard posts or the guntower. The ways north at J-4 and L-4 read as closed.
- I-8 to the central field (G-8), by H-8: open.
- Central field to Witchfire Glen (F-5), by F-7: open.
- Central field to the northeast, by the stream at G-6 and H-6: one way, arrow at G-6.
- Central field to Skyrend (D-8), by F-9 and E-8: open. Skyrend's west end is closed, with pale lines behind.
- F-9 to the large south field, by the stream at F-10: one way, arrow there.
- Large south field to the southwest valley (E-12), by the stream at F-11: one way, arrow there. The way back is the narrow path by H-13, G-13 and the bridge at F-14.
- Southwest valley to C-14: ends at a closed wall, as it should.

## What I am unsure of

- **C-14, the closed way.** It ends at x 436, by the height map. The game map ends it some 15 px further east.
- **East of J-9.** The map draws a lake, as the game map and the original do; the texture shows a valley of grass and rock at its west end. `stops.geojson` has unseen walls that stop people both ways at x 1249, right at the drawn line, so the closed line looks right.
- **West end of Skyrend.** The data has more ground west of x 320 than the map draws. It is as on the original; whether players get there is not proven.
- **Drops.** `finish` is NOT OK for drops: 84 beside walked floor without a line that the original does not have too. I read the 40 tallest in the list and cropped two places: the tallest (604, 1753) is off the drawn floor inside the rock, and those round (1250-1276, 1086-1101) are behind the closed end at J-9. The others I did not check one by one. Lint, reach, doors, labels, leaders and decor-check are OK.
