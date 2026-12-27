# West Sarutabaruta (115/0), surveyor, r0

The cover passes. 99.97% of the reached floor shows in a trim, and "Floor no picture shows" is empty.

| trim | shows | cover |
|---|---|---|
| `field` | the whole field with its cliffs, the floors inside the three towers, the tunnels at three exits | 99.97% |
| `tower-stairs` | the stairs from each tower's floor down to its Horutoto Ruins door | 99.07% |

## What is removed, and why

- **Trees and palms** are dropped by name: their crowns hid most of the missing floor.
- **Tower roofs and tunnel roofs** are cut 3 yalms over the floor, each in a box of its own. One cut over the whole map passed the cover too, but it took the cliffs away along the whole field.
- **The stairs** lie under the field, a rock and a cliff, so they have a trim of their own. The field trim excludes them. The terrain is dropped from `tower-stairs`: with it, the preview had 875 lines, nearly all of them stray; now it has 16.

The wall lines use the default settings. In the preview they follow the cliffs of the field. No other setting was tried.

## Remarks and findings

None in this round.

## Unsure

- **Towers:** the game map draws them as closed landmarks. The trims show the floor inside. Whether the map shows the inside or only the landmark is for the cartographer and the reviewer.
- **South coast:** the data has no water surface. That the dark ground is the sea bed is a reading of the pictures and the game map.
- **Clearing behind the pit** at (280, 304): the data says nobody reaches it, and the game map does not draw it. It stays in the field trim.
- **Leftover ground in `tower-stairs`:** patches of field beside the towers remain, since they belong to the tower objects.
