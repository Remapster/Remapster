# Surveyor's report, 223/101 (San d'Oria-Jeuno Airship), r0

This run is for a regeneration ticket: `settings.json` and `title.json` of this map changed on master. I did not touch them. The sandbox held no earlier `trim.json`, no feedback and no findings, so the trim is new.

## The trim

One trim, `cabins`, shows the whole deck of cabins below the main deck: bridge, side rooms, corridor, stairs and saloon. No room lies over another, so one trim is enough.

- `cut` above 2.0 yalms over the floor: removes the ceilings, which hid 64 % of the floor. The cut follows the floor, so it holds from the bridge (-4) up to the head of the stairs (3.1).

## Check

- Cover passes: 99.45 % of the floor shows.
- "Floor no picture shows" names one place people reach, at px (1021, 874): the edge of the landing under the top step of the stairs to the main deck. I left it, since removing the step would cut the stairs open.
- The other 27 places are floor nobody reaches. The ones I looked at are tops of walls and furniture at the edges of the rooms. The bow behind the rail also is floor nobody reaches, and the trim shows it.
- Wall lines: 15, with the default settings. They close around the rooms, except at the bow, which has no outer line. The handoff says where to take it from.
- There is no game map for this map, so nothing could be compared with one.

## Unsure

- Whether the double doors at the ends of the side arms should be drawn as ways out. The data has no exit or passage there; I passed them on as closed.
- The brief lists passages to the Main Deck at px (973, 921) and (1075, 940), 5 yalms up. I take them for the edges of the stair opening and not for ways; only the stairs lead up.
