import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='flat-tone':
        e['text']="compose now gives the way to West Ronfaure (16 yalm up) a slightly lighter tone from about x 575 (F003). The stairs down to 167/17 (8 yalm) keep the plain floor colour, as one step of tone is 15 yalm (F001), so there only the drawn stairs show the way down."
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, 167/16 Bostaunieux Oubliette, r0 of the run of 2026-12-31

One remark was new, no findings were open. The rest of the drawing is unchanged.

## Remarks
- hollows-with-water, done: `data-pit` is off all 13 closed lines it names (three in the crossing room, six in the two wide halls, four in the chambers). Their place and size are as before and there is no floor inside. compose fills none of them brown now. The handoff tells the decorator to fill each with `rm-f-pond`, and the old entry about dry pits is taken back.

## Handoff
- `dry-pits` is now `basins-are-ponds`; the entries on the crossing room and the halls say ponds.
- `flat-tone` is corrected: compose has two tones since F003.
- `gutters-left-out` now asks the editor about the gutters with shallow water, see below.

## Left out on purpose, as before
- Corner nooks of the square rooms (about 2 yalm), pilasters, drain outlets and grates.
- The gutters in the corridors and square rooms: too narrow for two lines.

## Unsure
- The brief's table of hollows with water also lists the gutters of the square rooms at (1056, 1056) and (1184, 1056), with shallow water 2 yalm down. W-12 asks for a pond at each hollow of that table, but the remark names only the 13 deep basins. The gutters are 3 px wide, so an edge on both sides would cover them. Left undrawn; the editor should say.
- The smaller pond of each pair in the halls is 6 by 4 px, so almost no pond colour will show in it.
- Until the decorator has filled the ponds, they show as bare paper in the preview.

## Checks
- reach: OK. lint: 33 loose ends and 6 stubs, as in the last run: door frames and doorway ends, all meant. doors: 25 without a line, all trap doors, lids or lifts in the floor. drops: 28 (21 in the last run), at the same kinds of place, now listed in shorter pieces: gutters, sunken room floors and steps at the mouths.
""")
