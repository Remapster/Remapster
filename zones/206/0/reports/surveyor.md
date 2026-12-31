# Qu'Bia Arena, 206/0 (Entrance): surveyor, r1

**What changed.** In r0 I took the hall west of the gate for the map. F003 is right that it is the other side: people arrive in the corridor east of the zone line, and the corridor and the round chamber are the map. The handoff now says so.

**One trim, `hall`,** with one cut 2 yalms over the floor. Its geometry is as in r0; it shows corridor, chamber and hall. Only its texts changed. The name is a poor fit now, but the wall lines take their ids from it and F001 cites them, so it stays.

**Cover.** It passes with 100%, but counts only the hall, since the data has the wrong side as walked (F004). For corridor and chamber I checked by hand: nothing at floor height is hidden, only rock ledges 2 yalms or more up.

**Findings.** F003: fixed.

**Unsure of**
- When F004 is fixed, the cut is measured from other floor. I expect the same picture, as both sides lie at about 24 yalms, but the cover must be run again.
- The points of the chamber's floor edge in `chamber-rim` are read off the height picture, to about 4 px.
