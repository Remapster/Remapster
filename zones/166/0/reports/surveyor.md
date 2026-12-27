# Survey of 166/0, Ranguemont Pass, r0 (regeneration ticket)

**The ticket.** It asks for the pit fill (W-12) in the hollow at D-5, where nobody can walk in. The trim needs no change for that: it already shows the pit open from above, and the data counts its bottom as unreached floor, which is not in the trim's target. I rewrote the handoff `north-west-hole`: it now says that nobody can get in, gives the pit's edge in px, and goes to the decorator too. The fill itself is for the later roles.

**Trims.** `trim.json` is unchanged. One trim, `pass`: all floor is on one level and no way crosses another. One operation, a cut 3 yalms over the floor, takes the ceilings off.

**Cover.** Run again, passes: 99.7 % of the floor is visible, and no patch of 20 square map units or more is missing.

**Wall lines.** Previewed again with the defaults: 28 lines that follow the tunnels. Inside the pit they make small rings; one edge is enough there.

**Feedback and findings.** None for this role.

**Unsure.**
- `north-west-hole`: that nobody can walk in comes from the ticket and fits the data; I cannot try it. The text of W-12 is not in this role's style guide pages, so I did not check the pit against it. The edge is read from the pictures, to about 2 px.
- `dark-sheets`: the data says water, the game map shows plain ground. Colour them or not?
- `north-way-beyond-cut`: a real tunnel to a chamber on no map, which the game map leaves out.
- `halls-are-street`: read as part of the way, against the brief's warning.
