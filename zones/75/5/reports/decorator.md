# Decorator, map 75/5 (Bhaflau Remnants), r1

Regeneration ticket: the remark `platform-stencil` is new. One finding in this round, F005.

- **F005: fixed.** "Alzadaal Undersea Ruins" stood twice at each side teleporter: once from me (r0) and once from `exits.json`. My two, `teleport.72.west` and `teleport.72.east`, are out, and `labels.json` is empty again. In the preview each side has one name.
- **`platform-stencil`: done in r0, unchanged.** The five teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px (its own size is 24), with their middles at (1024,1184), (1088,1120), (960,1120), (982,1014) and (1066,1014). The ten old shapes, `teleporter.base.*` and `teleporter.disc.*`, are out.
- **Unchanged:** the four stair lines in the corridor, and no red arrow at the ledge at y 996.
- **Handoff:** `teleporters-to-72` now says that the names come from `exits.json`.
