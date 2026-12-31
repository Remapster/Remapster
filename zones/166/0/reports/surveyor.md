# Survey of 166/0, Ranguemont Pass, r0 (regeneration ticket #1023)

**The ticket.** The tunnel north of D-5, its door and the round chamber at E-4 now belong to this map. The trim needs no change for that: its one cut follows the floor, so it opens the new part too.

**Trims.** `trim.json` is unchanged. One trim, `pass`: all floor is on one level and no way crosses another. One operation, a cut 3 yalms over the floor, takes the ceilings off.

**Remark `chamber-in-data`: done, with the trim as it was.**
- The floor shows from the tunnel's mouth to the back of the chamber. Only specks at the edges stay hidden.
- The rock face at the mouth is cut off, and no wall line crosses there. A pale crease on the ground is all that is left of it.
- The machine stays, cut 3 yalms over the floor, with the floor open all round it.
- The rest of the trim is as it was.

**Cover.** Passes: 99.8 % of the floor is visible, and no patch of 20 square map units or more is missing.

**Wall lines.** Previewed with the defaults: 43 lines. They follow the tunnel up to the door. In the round chamber they are only short pieces, as pillars and niches break the wall. I changed no setting for that: the cartographer's remark asks for one smooth round line there, and the handoff gives its middle and size.

**Handoff.** New: `north-way-to-chamber`, `round-chamber-wall`, `chamber-machine`. The first replaces `north-way-beyond-cut`. `north-west-hole` now says that the hollow at D-5 holds water, after the cartographer's remark `hollows-with-water`; before, it called it a dry pit.

**Findings.** None for this role.

**Unsure.**
- `round-chamber-wall`: whether the round line should run at the pillars (about 24 px from the middle) or at the back of the niches (27 to 30 px). The cartographer decides.
- `north-way-to-chamber`: that people walk through the rock face comes from the remark. The floor data runs through it, but I cannot try it.
- `dark-sheets`: the data says water, the game map shows plain ground. Colour them or not?
- `halls-are-street`: read as part of the way, against the brief's warning.
