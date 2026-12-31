# Review of map 94/2, Windurst Waters [S], regeneration run for ticket #901, r0

All 45 cells looked at. The new remark blacktea-south-end-open is followed and F007 is fixed: the river's banks stop apart in the south and the water fades out between them. The earlier remarks (islet-paler-line, grove-yard-paler-lines, pond-green-water, river-name-on-water, west-gate-one-way, south-gate-one-way) still hold. No new finding.

## Routes

- Path north to 94/1 to the lakeside street: H-5, H-6, I-6, H-7, H-8. Open all the way; the path fades out at the passage.
- Forked bridge, east arm, to the Rhinostery: I-6, I-7. It ends at a torn gap over the pond. The handoff bridge-broken says why.
- Lakeside street to the Rhinostery: H-8, I-8, J-8. Open over the stone bridge.
- Rhinostery to the jetty's platform: J-8, K-8, L-8. Open; the platform is a dead end over the water, as on the game map.
- Rhinostery to the lower terrace: I-9, J-9. Down the pale stairs; the ledge beside them needs no arrow, as the stairs lead back up.
- Gingerberry Grove's road to the street: D-8, E-8, F-8, G-8. One way through the west gate, shown by the red arrow. The road fades out in the west where the data ends.
- South road to the street: G-11, G-10, H-10, H-9, H-8. One way through the south gate, shown by the red arrow. The road fades out in the south where the data ends.
- Street to the shops on the pond: G-8, G-7, H-7. Only the west shop has a walkway. The game map draws one to each of the others, the data has none.
- Grove yard and islet: D-6 to E-7, H-7, I-7. No way to either; their paler lines say so.
- Blacktea River: L-3, L-4, L-5, M-5, L-6, M-6. No way for people; both ends are open and fade out.

## What I am unsure of

- **The river's south end.** It ends about 80 to 135 px north of where the game map ends it, because ground lies over it in the data. The east bank turns inward for its last 20 px, as the water's edge does in the data, so the open end is narrower than the river. I took this as right.
- **The grove yard.** The cartographer asks an editor to confirm it (handoff paler-parts-ask): the floor data is missing in an exact rectangle there, which may be a gap in the data. I judged only that the remark is followed.
- **The roads behind the gates.** The data calls both out of reach. The remarks keep them as drawn, so their full strength is no finding.
- **Colour of 94/1.** The remark pond-green-water says its waters turn green as well. That map cannot be seen from here.
- **What else changed.** The sandbox has no copy of the last run's files, so I could not compare the shapes one by one. `gone.md` lists nothing gone.

## The checks

- labels, leaders and doors: nothing listed.
- lint: five free ends, all meant (the four ends of the river's banks, the ledge beside the Rhinostery's stairs).
- reach: ten places, all with a handoff; I agree with the reasons.
- drops: 19 beside walked floor with no line. I cropped two places: at (944,986) it is a small raised thing on the street, about 14 by 7 px, and at (1250,928) a small platform; neither is a ledge. The others I judged by place and size only: under the gold houses, at the gate towers, on wooded ground nobody gets to, or short pieces.
- decor-check: the four towers and the two beds on walls, all meant.
- For the cells I read the map pictures, not the data sheets beside them. I compared the river's south end and the two drops above with the data.
