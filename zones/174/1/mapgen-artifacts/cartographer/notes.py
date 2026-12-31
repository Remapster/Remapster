import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='boulders':
        e['applies_to']={'box':[984,798,1064,864]}
        e['text']=("The north hall is closed at the row of boulders, as the remark boulder-row-closes-hall asks: nobody gets past them, tried in the game on 2026-12-30. "
         "One wall runs along their north foot, one along their south foot, and bare paper lies between, without floor, side walls or a hole mark. "
         "This replaces the earlier handoffs, the surveyor's too, that call the hall one open floor. The game map draws the hall open here: the difference is meant. "
         "The piece north of the rocks is reached only from map 174/2. Do not draw the rocks as something people can walk past. "
         "The coffer at (1005, 839) lies on the floor, only about 3 px south of the south wall; the one at (1043, 809) lies north of the north wall.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, map 174/1 (Kuftal Tunnel), r0

A run for a regeneration ticket: one new remark, no findings for the cartographer.

## Remark
- `boulder-row-closes-hall`: done. The north hall is closed by two natural walls, along the north and the south foot of the boulders, on the points the remark gives. The last point of the south wall is (1060, 861) instead of (1061, 861), so that it ends on the east wall. The floor between them is out, and bare paper stays there.
- The pieces of the west and east wall between the two lines are out too, as no floor lies beside them any more.
- The hall north of the rocks stays, open to map 174/2. The hall south of them is as it was.
- The handoff `boulders` said that the hall is one open floor. It now says that it is closed.

## Kept from the last run
- Everything else in the drawing: the lower way, the climbing way, the terrace with its ledge, and the tunnel south.
- The way that climbs from the lower way to the terrace, and the way north-east to map 174/2, are drawn although the game map leaves them out.
- The fence on the terrace's edge and low rocks inside the floor are left out.

## Checks
- `finish`: lint, reach and doors are clean. It lists four drops without a line. Two are sides of the boulders, now in the bare paper. Two of 1.2 yalm, near (1130, 905) and (1046, 1033), were there before; the last run took them for sides of rock bulges, and they were not looked at in 3D.

## Unsure
- Whether map 174/2 shows its side of the north hall in a way that fits: it is now a short dead end there. Its drawing is not in this data.
- The tunnel past the zone line: players may never see its last part. The game map stops sooner.
- How the two passages run on in map 174/2: the 40 px go straight on, as its floor is not in this data.
''')
