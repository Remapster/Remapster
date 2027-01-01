# Korroloka Tunnel (173/1), round 1

No person's notes and no findings this round.

- Traced wall lines redrawn with fewer points; several short ones joined into long runs under the first id.
- Ledge edges closed where the traced lines break; both sides of the two rock bridges added.
- Floor the game's map leaves out is drawn: loop passage, spring cave, south and north-west passages.
- West of x 256 (outside this map's data) follows the game's map, with its two pits, checked in 3D views of the whole zone.
- Left out on purpose: rock pillars, boulder plates of 1 to 1.5 yalms, the five holes high in the spring cave's wall, the tunnel past the Zeruhn Mines line.

Unsure: the exact west wall line and pit shapes; whether the boulder plates should be shown.

# Round 2

- F005: hand-set tone heights cleared; the hall is plain, as on map 173/2.
- F002: the wall now meets the south rim of the south pit.
- F006: dashed hall edges added under both rock bridges.

# Regeneration ticket #350

- The two west pits are the only holes or pits on this map. Each is now one closed line, along the cavern wall too; the cavern wall's own line stops at the pit on both sides, so no line is there twice.
- They carry data-pit="1", not the data-hole="1" of the ticket. The style guide goes first, and W-12 names these two pits. In 3D views of the whole zone both open into one closed gully about 8 yalms down, with dark ends and no way on.
- The south rim of the south pit moved up to 4 px south, to where the 3D view shows it.
- Everything else is as it was.

Unsure: how far the north pit runs in under the cavern wall. Its line stays on the wall, about 10 px north of the rim the surveyor read, so that no strip of floor is left between them.

# Regeneration ticket, 2026-12-31

- Remark hollows-with-water: the two west hollows are ponds. data-pit is off ledge-2 and ledge-3, and nothing fills them brown now. Lines, rims and walls are where they were, with no floor inside. The handoff west-ponds asks the decorator for the pond colour and takes back the older west-pits. What the sections above say about dry pits there no longer holds.
- F010: the two free-standing rocks in the hall have closed outlines, wall-12 and wall-13, and their floor is taken out. The decorator takes out outcrop-1 and outcrop-2.
- `svgq.py finish` still names one door and 42 low drops with no line. The door is the giant clam on open floor. The drops are up to 2 yalms; I did not go through them one by one, and most lie where the boulder plates left out on purpose are.

Unsure: two rock stubs at (525, 1248) and (1165, 1120) are 10 px from tip to tip and under 6 square yalms, at the lower limit of W-08. F010 does not name them, so they have no line.
