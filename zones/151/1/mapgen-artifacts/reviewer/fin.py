import json
p = 'out/review-delta.json'
d = json.load(open(p))
d['summary'] = ("The three new remarks are followed: ledge-1 shuts the middle west arch, the hall statue is as small as its stone, "
                "and the small room shows the platform's horseshoe edge. The narrow door now shows its true width. "
                "The map matches the data and the game map, every way people can walk is open, and no finding is left open.")
d['remarks'] = {"cartographer:statue-rock-ledge": "followed",
                "decorator:hall-statue-size": "followed",
                "decorator:statue-room-dais": "followed"}
d['new'] = []
d['changes'] = [
    {"id": "F003", "status": "fixed",
     "why": "The ring has a radius of 4 px round (930,1056) and its dot 1.5 px, as the remark hall-statue-size asks, and it covers the stone. "
            "The arch is shut by ledge-1 now, so the ring plugs no way. It touches ledge-1 by a fraction of a px near (934,1060); "
            "both have the measures the remarks give, so that stays. The horseshoe edge in the small room is right too, by the remark statue-room-dais."},
    {"id": "F004", "status": "fixed",
     "why": "In the finished map the wall steps in by 2 px on both sides at (1184,1042); the door is 8 px from line middle to line middle, narrower than the corridor, and open."},
    {"id": "F001", "status": "accepted",
     "why": "The rock fills this finding asked for are gone, and that is right: W-08 of 2026-12-30 is newer and wants a closed outline with bare paper inside. "
            "All six rocks are drawn so, also the three smaller ones, so that they look alike. This settles the question in the handoffs hall-pillars and rocks-bare-paper."}]
json.dump(d, open(p, 'w'), indent=1)
open('out/report.md', 'w').write("""# Review r0, map 151/1

- The three remarks of the ticket are followed: statue-rock-ledge, hall-statue-size and statue-room-dais.
- F003 and F004 are fixed. No new finding.
- F001: the rock fills it once asked for are gone. That is right, as W-08 of 2026-12-30 is newer and wants bare paper inside.

## Routes

- Meriphataud Mountains exit to the great hall, by E-8, F-8, G-8, then G-7 or G-9: four ways lead into the hall from the west and two of them come in from the north and south corridors; the middle arch is plainly shut by a line with the statue behind it.
- Great hall to the passage at (896,864), by H-8, H-7, G-7: open all the way, fades out.
- Great hall to the passage at (1280,992), by H-8, I-8, J-8: through the narrow door and the octagon, up the stairs; open.
- Great hall to the passage at (1152,1312), by H-9, H-10, I-10: open, fades out.
- Ring from the south corridor to the east corridor, by H-9, I-9, I-8: open through the octagon at (1120,1184).
- Great hall to the small statue room, by H-8, H-9: open; a dead end that the statue explains.

## Unsure

- For the editors: the ring of the hall statue touches ledge-1 at its lower right, near (934,1060), and a thin gap is left at its upper right. It shows only close up. Both follow the measures in the remarks, so it is no finding. If it should be clear, ledge-1 would have to run about 1 px farther out there.
- The game map draws neither the six rocks nor the two statues, and it shows the middle arch open. The map differs there on purpose, by W-08 and the remarks.

## Tool lines judged and not raised

- Doors without a line: _47a is the trap door, plain floor (R-07); _47b, _47c, _47j and _47k are small fittings beside the real doors.
- Drops without a line: feet and tops of the hall's rock wall and pillars, whose line runs a little beside them; the hall statue's platform, whose front is ledge-1; and the platform in the small room, whose edge the decorator drew.
- stops.geojson has a drop at (1005,1104), half a yalm long with a height of -17.6 yalm. It lies at the foot of the hall's wall and I take it for a fault in the data.
""")
