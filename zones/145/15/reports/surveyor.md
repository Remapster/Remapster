# Giddeus, map 145/15: survey, r0

The trim is unchanged. The ticket asks for the style guide of today; what it changes here is in the handoff, not in what must be removed.

## The trim

One trim, `caves`: the map has one level and no floor people walk on lies over other floor.

- Three cuts at 3 yalms over the floor take the rock ceiling, and the canopies of the north-west chambers, off the passages around the central cave.
- Two cuts at fixed heights (-11, then -7 from y 249 south) do the same for the central cave. No path on this map reaches its floor, so a cut over the floor takes its height from elsewhere and removes the south end.

The cover passes: 99.6% of the floor shows. What is hidden is thin strips along the rock walls. "Floor no picture shows" names one patch, 30.8 square map units at (213, 200) that nobody reaches. In 3D it is the woven canopy round the walls of the east chamber, 6 yalms up: no floor (F-05), so it stays away.

There were no remarks and no findings for the surveyor.

## Checked against the style guide

- Holes and pits: none seen in the trim's picture. The round spots in the east chamber are stone stumps, those in the west chamber pots.
- Rooms: none. The chambers behind the door are floor with walls (R-02).
- The central cave is reached from map 145/1, so its lines are not lightened (F-03).
- The short way north of the east chamber has solid stone across its mouth and stays out, as F001 settled. The passage to 145/0 in the brief is the canopy.

## Wall lines

They are missing along the central passage and run inside the pots in the west chamber. Tried without saving: `waist_yalm` 0.5, `reach_yalm` 4, `ignore_objects_sq_yalm` 150. Only the first was looked at in the picture: it takes the ring in the west chamber away, but also that chamber's north wall, and brings no line to the central passage. The other two hardly changed the counts. All stay at the default.

## Unsure

- The two central cuts leave a notch of about one yalm at y 249. One cut height does not fit, as the ceiling in the north is lower than the floor in the south.
- The north way: the zone's data has the map 145/0 road above it, but whether the game ever opens the stone is not in the data seen here.
