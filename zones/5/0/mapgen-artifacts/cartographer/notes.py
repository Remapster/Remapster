import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ridge-tunnels':
        e['text']=("The dashed ways inside the ridge are three storeys of ice tunnels that players do reach, so their sides have full strength like every other covered way (remark ridge-tunnels-full). The data counts them as unreached only because it does not follow drops. Where two storeys cross, the lower one is broken off under the upper one, on purpose. Doors _051 to _057 are openings in the falls above them, so no line is open there; by the remark, a chute leads from _052 down to the middle storey. The remark also names a Home Point at about (848,1103) in the lowest storey, beside exit z05a. The brief's markers do not list it.")
    if e['id']=='ridge-tunnels-reach':
        e['text']="What svgq reach reports here is cut out by the dashed sides of tunnels and by the falls that lead down only. Players get in by drops, which the check does not follow. No walkway is shut."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Uleguerand Range, map 5/0, round r0

## This round

- ridge-tunnels-full: done. `data-unreached="1"` is off all 43 dashed sides of the tunnels inside Thousandfall Ridge, wall-91 to wall-133. They now have the same strength as the other covered ways. No point of any line moved, and the lower storey is still broken off under the upper one where two cross.
- The handoff no longer calls these tunnels pale or unreached, and it names the Home Point of the remark.

Nothing else changed in the drawing. There were no findings.

## What the drawing holds

- The snow fields, from the walkable floor, simplified to the outline of the game map. The ledges inside them are the traced lines, joined to the field edges.
- The ice tunnels, which the game map leaves out except for their mouths: covered ways with dashed sides. Under a field only the dashed sides show.
- Eleven holes that drop into the tunnels, and eight cracks in the ice as pits.
- The seven exits to Bearclaw Pinnacle and Xarcabard.

## On purpose

- The falls of Thousandfall Ridge are floor, though the data has none there: the game map draws the land through. Only the cliff at their foot has a line.
- The foot of the falls ends beside the two mouths of the tunnel round the ridge, so that these open onto the low fields.
- Tunnel lines are regularised to straight runs with cut corners; the real walls wander by a pixel or two.
- Traced lines of the crags outside the fields, small rocks and one-pixel posts are left out.
- z054 and z056 have no floor past the exit, as it would lie over the field.

## Checks

`svgq.py finish` still lists loose ends, cut-off spots, doors and drops. No line moved this round, so none of them is new, and I did not go through them again one by one.

## Unsure

- Three storeys in one place are hard to read, and at full strength the dashes stand out more over the falls.
- The Home Point at about (848,1103) comes from the remark; the brief's markers do not list it.
- Whether the top of the falls needs a line too.
- The floor colour changes abruptly halfway down the falls, because the data has no walkable heights there. It is open as F007, for compose.
- Whether the tunnel south of Bearclaw Pinnacle can be walked through: the picture says yes, the data says no.
''')
