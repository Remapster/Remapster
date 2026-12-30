# Western Altepa Desert, map 125/0, regeneration of 2026-12-30, round r1

There was no feedback for the cartographer. Round r1 had one finding:

- **F008:** fixed. The mouth of the way to z3hc, in the plateau ruin, is open again. Steps lead up to it beside the drop, which I had missed.

The rest is from round r0, brought up to date.

- **F007:** fixed. At the mouth to Korroloka Tunnel the floor's edge now follows the cliff line.

## The whole desert (#283)

I compared the floor people can reach with the drawing. Nearly all of the desert was there already, with full lines. Three places were cut off by a cliff line that ran across the sand; it now follows the cliff in the texture:

- D-10, west side of the big hill
- E-12, south end of Scorchvale
- F-9, south-west corner of the bay

## Drops at the trenches

- **Mouths of covered ways.** Seven open about 2.8 yalm up in a trench wall. Each has a ledge across it, and needs a red arrow from the decorator. The eighth, z3hc, has steps and is open.
- **Stone slabs at four trench ends.** Their outer edge is a drop of about 1.7 yalm, so it has a short ledge. The trench ends stay open.

## Exit caves

They are in the data now. The way to Kuftal Tunnel has its loop to the south. The ways to Korroloka Tunnel and Rabao stay about 10 and 6 px beside their true place, because they really run under the cliff line.

## Left as it was

- The low desert outside the cliffs: five fading strips, as on the game map. The data gives no way to it.
- Revelation Rock, the high plateau, the ponds and the other ruin walls.
- Names and their second lines (#92) are the decorator's. My handoff names three that lie on lines in my preview.

## Unsure

- **Ledge or open mouth.** The style guide wants a line at every drop, but no line across the mouth of a covered way. I chose the line, since the data finds no way back up at six of the seven. An editor may see it the other way.
- **Exits by these mouths.** If nobody can climb up to them, people only arrive there, and the brown exit arrows would be wrong. For z3ho the data says there is a way back up. In the corner beside the mouths a steep slope also leads to a small landing, which ends about 1.5 yalm short of the opening. Whether people can step across has to be tried in the game.
- **Stone slabs.** That people get in round the slab is my reading of the heights and the 3D view.
- Still open from the last run: the hole in the trench wall at (1030, 1103), the blind cave at (752, 1510), whether the pit in the central court leads down to Quicksand Caves, and the south and west edge of the high plateau.

## Checks

`svgq finish` still lists loose ends, doors and drops. The loose ends are ledge strokes and fading ends, and the doors are pillars and blocks, apart from _3h0, which has its opening. I did not go through the list of about 3,500 drops one by one; I went through the lines in `stops.geojson` that have no drawn line near them.
