# Surveyor's report, map 33/0 (Al'Taieu), round r2

## Result

**The cover does not pass.** 88.4 % of all reached floor shows; 98 % is asked. The trims are otherwise done.

| trim | shows | its target visible |
|---|---|---|
| `sea` | the whole map, causeway and shrines standing | 88.3 % |
| `under-causeway` | the water under the causeway and its gate | 98.9 % |

## Why it does not pass

The data has a flat water floor at height 0, laid in square tiles of 8 map units. It runs on under the solid banks, whose ground is 2 to 5 yalms high. The data counts it as reached. About 5800 of 50105 square map units are hidden, nearly all of it this floor.

- With the banks cut away, the cover calls it empty: nothing is drawn there. No trim can show it.
- `notfloor` would take it out of the count. I did not use it: the style guide does not list such floor, and it is more than a tenth of the map's floor.
- In r2 I tried once more with the underside of the water kept: a trim without the banks still leaves this floor empty, and the cover of the whole map reaches 89.7 % at best.

**To decide, by an editor: may floor buried under solid ground count as no floor?**

- If yes: `scratch/option-notfloor.json` is ready to become `out/trim.json`. It has the same trims and 500 small `notfloor` boxes over the banks, made by a script (`scratch/boxes3.py`). The cover passes with it: 98.2 %. It takes 5061 square map units out of the count, about 56 of them floor that shows now, along the shore. Leaving the floor out where the floor data is made would be cleaner than so many boxes.
- If no: the cover cannot pass on this map.

## Operations

- `sea` and `under-causeway`: drop corals and sea plants; drop the underside of the water, whose dark pattern hid the shelves in the shallows. The game map draws neither.
- `under-causeway` also: drop the causeway with its gate and ramp.

## Wall lines

Previewed for both trims, with the default settings. The lines along the banks are broken, with long stretches missing, because the floor does not end at the banks. Three other settings (shortest line 14, waist 2, cliff drop 4) did not close them, so none is saved.

## Remarks and findings

None were given.

## Unsure

- Whether the buried water floor may be left out of the count.
- Whether people can walk under the causeway everywhere. The gate leaves room (its underside is at 7.2 yalms); I did not check the low end of the ramp.
- "Floor no picture shows" also lists places it says are not drawn even untrimmed. I took them for the same water floor from their height and position, and did not look at each one in 3D.
