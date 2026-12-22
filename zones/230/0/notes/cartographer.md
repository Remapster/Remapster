# Southern San d'Oria, 230/0, round 1

The drawing is built by `scratch/build.py` from corners read off the traced lines; each wall keeps the id of the traced line it follows.

- **tanners-one-room**: one outline for 326 and 327, open at the two doors; the walkway is one shape with one edge line. I kept its two ends, because the upper texture shows a wooden deck there and the game's map draws them.
- **Earlier fixes kept**: arcades open at street level (F001), no kerb brackets (F007), the walkway by the octagonal block (F010), no wall across the bridge at (717,838) (F011), no solid line on a dashed one (F013), no specks (F016), stable square closed (F017), residential exit open between its gate posts (F028), no stray bits on the Tanners' walkway (F029).
- **Left out on purpose**: market stalls, lamp posts, benches, gate pillars, the low garden walls in the residential alley, the fountain, the wall bars standing apart from any floor, and the low ledge under the balcony at (768-806, 960-998).
- **Moved**: the caps of the tavern balcony by 2 px, so the doors _6en and _6el stay open.

Unsure:
- Whether the open deck sides at the arches read better than solid ones.
- The curved roads past the two Ronfaure exits are smoothed; their outer edges have buttresses.
- The diagonal bridge at (704-736, 872-900) ends against a wall in the data; it is drawn as a dead end.
