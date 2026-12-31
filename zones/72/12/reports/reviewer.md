# Review r0 of map 72/12, Alzadaal Undersea Ruins, for the regeneration ticket

I found nothing new, and no finding is open. The decorator followed both remarks:

- `no-drop-low-hall`: both red arrows are gone. The two ledge lines stay, without a gap.
- `platform-stencil`: the four platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px, at the given middles. The texture has the platforms at the same spots. The old drawing of them is gone.

## Routes

- Caedarva Mire (Map #2) to the north-west hall, by G-5, G-6 and G-7: open through all three door frames and down the stairs. The hall ends at the ledge and the balcony; nothing raised.
- Caedarva Mire (Map #1) to the south-east hall, by K-9, J-9 and I-9: the same hall turned, open in the same way; nothing raised.
- From one hall to the other: no way on this map, as the handoff `two-halls` says. The game map shows none either.

## What the checks flag, and why it is no finding

- `reach` calls both exits shut. It counts the door frames as walls; the openings are true to the data and the ways are open.
- `doors` lists _203 and _204 without a line. They are openings in the corridors, as they should be. _20r and _20s lie far outside the drawn halls.
- `drops` lists steps of 1 yalm at the two corner platforms. The stencil shows the platforms.

## What I am unsure of

- **The low part of each hall, behind the ledge.** The data says nobody gets there, and the test in the game agrees. Its walls have full strength. F-03 makes lines paler only where the game map also leaves the floor colour out; here the game map fills this part with it, so F-03 leaves the choice to an editor. I raised nothing.
- **No sign says that the low part is out of reach.** A player may look for a way down. The remark asks for no arrow there, and the style guide has no sign for it.
