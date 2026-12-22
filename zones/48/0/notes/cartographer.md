# Al Zahbi (48), map 1: round 1

No notes and no findings were open this round.

## What I did
- I put the street layer's traced lines into one group per place: North Gate, West Gate, Bastion, North Square, Hall of Binding, Ulthalam Parade, Chocobo Alley, Galeserpent Square and Springserpent Square. The bridges layer traced the same walls again, so I left its copies out. Ends that nearly met are joined (snap).
- Level 0 floor is the walkable floor, with gaps closed, the moat water cut out and small holes (posts, stalls, planters) filled. These are left as holes: the tower blocks, the Springserpent canopy, and the solid masses between the tunnels.
- Level 1 is the gate-tunnel decks as plain bars (P7-P25), the diagonal bridge P6, and the three small tower-bridge boxes (P26-P28). The tunnel walls under the decks are in walls-hidden.
- Exits: north, west and east have context roads with no walls past the zone line. The residential passage stops at the zone line.

## Lines I moved or removed on purpose
- I drew the moat edges myself, following the water's edge. The tracer had left only short bits (t167d0 and ta3106 now carry the whole runs; tb7a75, t669a2, t76caa and te0dd5 are gone).
- I opened the plaza tongues that lead to the north and west Bastion tunnels. tfe5de, t2927a, t82e3c and t968e5 had crossed them.
- Several traced lines lie under the ring walkway, the "lie under the floor" ones: t2ad5f and tb090b in North Square, and t07489 and tacb62 in Springserpent. They had walled the ring shut. Each now runs straight along the ring's edge.
- These traced lines shut gate tunnels across their width: t0a200, t5770e, t1dcb5, ta64a5, t55c74, t6c6b0 and tb3962. I took those pieces out.
- Removed: the centre lines of North Square's fountain (the decorator's), the stray stub t125e8 in the Hall, and tea94a, which now lies along the diagonal walkway edge.

## Unsure
- Hall of Binding: I filled it as floor because the game map shows a room, though the pit floor is about 14 yalm down and the data marks most of it as unreached.
- The small side doors at the tunnel mouths sit right under deck edges, so `svgq doors` reports them as "wall through". I kept the deck edges whole.
- The raised ring walkways reached through the gate-tower doors are drawn as street, not interiors, following the game map.
- Some short drops are left without lines: the sides of stairs, and the stall roofs in Ulthalam Parade that show in the bridges layer.
- The tunnel ends on the outer walls (west of Chocobo Alley, east of Galeserpent and Springserpent) are drawn as they were traced, as short niches. I could not tell whether they lead anywhere.

## Round 2
- F003, F005, F001 and F004 are fixed as replied in replies.json. The deck edges wall-148 and wall-151 are now hidden lines.
- I refused F002: the street and bridges heights both put the West Gate plaza's edge at x 774, not 790.
