# Meriphataud Mountains, round r1

**Findings**
- F001: the two ledges under Drogaroga's Spine now run along the middle of the bone, so that it covers them. They lie 4 to 8 px south of the real edge there.
- F003: the road bank `ledge-6` is taken out.
- F002 (for compose): in this round's preview the shadow under the Spine's east half falls to the south, with no patch to the north. The cause in compose may still be there.

**Drawn**
- The outer cliff and 15 rock islands follow the edge of the walkable floor, smoothed, with few points.
- The canyon steps of Galesmouth and the bank under Drogaroga's Spine are one ledge each, at the upper edge, except under the bone (F001).
- The four exits are open. The way into Castle Oztroja is covered.

**Moved or left out on purpose**
- Narrow ways are 2 to 3 px wider on each side than in the data, so that they read as open.
- The Spine and the second bone are left to the decorator; the floor runs on under them.
- Small arcs in the traced lines, cacti and single rocks are left out.
- The strip people may walk on top of the Spine is not drawn: the game map shows no way there.
- No arches for hillocks: a search of the height map found no round one that is steep enough.

**Unsure**
- The road banks. They are real drops (W-05), but the game map draws none, and as short lines they can look scattered until the road is drawn. All are in the group `road-banks`, easy to take out.
- Whether the bank at the Spine's west end reads well once the landmark lies on it.
