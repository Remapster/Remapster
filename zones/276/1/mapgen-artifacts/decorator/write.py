import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='four-gates-named':
        e['text']=("Moh Gates (919, 254), Woh Gates (468, 952), Sih Gates (1684, 760) and Dho Gates (1108, 1535) have their names, small and pale, beside their end chambers (N-02). Woh Gates and Sih Gates moved with their markers in this run, as the remark teleport-names-follow asks: only the anchors changed, by (-3, -8) and (-5, -11) px, and the names kept their offsets. Both therefore stand a little higher beside their chambers than before, and Sih Gates is 5 px from the chamber's wall, where it was 10; that is over the 3 px of the rule. The teleporters to map 276/2 have no name, as they stay inside the zone.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, 276/1 Ra'Kaznar Inner Court, round r0

## Remarks

- **teleport-names-follow: done.** The anchor of Sih Gates is now at (1684, 760) instead of (1689, 771), that of Woh Gates at (468, 952) instead of (471, 960). Both names kept their offsets, so they stand to their markers as before. The places in their notes are updated too.
- **west-shaft-label: still followed, nothing changed.** The name Outer Ra'Kaznar stands on one line south-east of the shaft, with its leader from (1165, 888) and no arrow. No sign for the lift is drawn.

## Also changed

- **Handoff:** the entry four-gates-named has the new places. Its question, whether people only arrive at the four gates, is taken out: the remark calls Sih Gates and Woh Gates teleports and keeps their names.
- `decor.svg` and the other three labels are as they were.

## Checked

- The label, leader and decor checks are clean.
- The whole preview was looked at once, and both moved names close up. The rest of the map was not compared with the game map again.

## Unsure

- Sih Gates is now 5 px from its chamber's wall, where it was 10. The rule asks for 3, so the offset stayed as it was.
- The place of the exit to Outer Ra'Kaznar is set by hand and not exact.
""")
