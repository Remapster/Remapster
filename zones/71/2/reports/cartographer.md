# Cartographer's report, map 71/2, round r1

## This round
- F001, fixed: the sand in the four pits is natural ground, the stone border and ramps stay laid floor. Nothing else changed.
- The brief changed only by the notes handed to the decorator; they ask nothing of the drawing.

## Drawn
- Four squares of one shape, mirrored: pit with two gate ways, stands, bay of the machines, wooden stand, stairs, gallery round it.
- Gallery and four bridges on the upper level; the ways under the gallery are dashed.
- The entrance corridor, open to the north, with a short way past it.
- Eight passages behind the gates, as covered ways. The game map does not show them.

## Moved or left out on purpose
- Door frames, the stone blocks behind the stalls, pillar feet and the machines' cages have no wall lines.
- Three blind alcoves under the gallery are left out.
- The bridges are drawn at one width; their slightly narrower ends are left out.

## Checks
- `svgq finish` reports loose ends: the feet and tops of the stairs' walls and the low ends of the wooden stands. They end in the open on purpose.
- It reports 16 slivers: the 3 px of stone border beside the sand in the gate ways. They are the border's true width.
- It reports islands: see `islands-meant` in the handoff.
- It reports no line at the doors _jz7 and _jz8. All eight gates stand in dashed ways under the gallery, drawn at the passage's width (21 px); the doors are 14 px wide.

## Unsure
- Whether the gate passages should be covered ways, rooms, or left out as on the game map.
- Whether the entrance should count as an exit: the brief lists none, the game map names Aht Urhgan Whitegate.
- Whether players can enter the stands and gallery. The data's paths do not reach them; they are drawn at full strength, following the surveyor's reading.
- Heights hardly show: 8 yalm between pit and gallery is too little for the usual tones. The heights are left as mapgen sets them.
