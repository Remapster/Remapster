# Surveyor notes: 235 Bastok Markets, run 1

There were no notes and no open findings. The history in findings.json is about an older drawing; I read it for context only.

## Layers
- **L0**: the streets, the plazas, every shop's ground floor and the auction stairs. It has one relative cut (above 2) that takes off the shop roofs, the canopies and the arches over the north road.
  - The roofs of the eight oval shops (`shp_center_h`, `shp_cen_cap_h`, `shp_prt1/2/3_h`, `shp_prt2_cap_h`) are notfloor. They had counted as reached floor, about 1115 m.u.², and that kept the cut above them.
  - The two market-stall tops (`tent_b_h`) and the West Gate domes and caps are notfloor too.
  - Keeps put back the landmarks the game map draws over no floor: the main tower, its pipes, the side towers, the Metalworks block and chimneys, and the body of the West Auction House (box-limited so it leaves its arcade open).
- **L1**: the West Gate upper storeys (sa285-287) and their terraces. It has a fixed cut at 18.6 yalm (roofs, ceilings and awnings). Upper floors lie at 16 to 18.

## Cover
L0 is at 99.7%, L1 at 100% and all floor at 99.7%. Every room is at 99.9% or more. The only hidden target is the plaza under the two solid auction stairs.

## Unsure
- The oval shop roofs: I take them for unreachable. The reach data counted them as floor, the railed east terrace of the Goldsmiths' included. If a player can stand there, the notfloor is wrong for that piece.
- The "20.1 yalm" storey that rooms lists in sa285-287 is unreached (loft or shelf tops). The L1 cut removes it.
- The wall preview looked clean in both layers, with no crossings and no loose ends. I did not go through every short stub.
