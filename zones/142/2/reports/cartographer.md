# Yughott Grotto, 142/2: cartographer, r0

There were no remarks and no findings.

**Drawn.** One cave floor on natural ground with natural walls, from the traced lines, simplified a little. A notch at (1076, 705) is gone, and the tips of the rock spits at (1002, 744) and (1003, 1042) are closed to a point.

**Exits.** All three are open. Walls stop at the zone lines; the floor goes on in `context` as far as the game map draws it. The tunnel and green chamber in the south-east, and the far ends of the west and north-east tunnels, are left out.

**More than the game map shows.**
- Six walked side tunnels, open. Their lines lie 1 to 4 px outside the traced ones, at the edge of the rock.
- Five side tunnels nobody reaches, as floor behind a ledge.
- Two pillars as holes, four low rocks as ledges. Two smaller pillars and one hump have no line.

**Checks.** `lint` finds nothing and all exits are reached. `reach` lists the five closed tunnels as islands, as meant. The drops it leaves open were looked at: they lie past the exits, or beside a line already drawn.

**Unsure.**
- Whether the editors want the eleven side tunnels: the guide asks for all floor, the game map has none of them.
- Whether the green chamber should stay out.
- Whether the four low rocks need their ledges.
