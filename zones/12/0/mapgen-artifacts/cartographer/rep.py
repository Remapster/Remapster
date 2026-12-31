p='out/report.md'; s=open(p).read()
new='''# Newton Movalpolos, map 12/0

## Regeneration of 2026-12-31, round r0

- **tunnel-end-f11:** done. A wall line now closes the tunnel south of the round hall at x 800, where its ground ends (`wall-7`, with the edge of `floor-14`). The handoff entry `dead-end-south` says so.
- **The ticket (E-02):** nothing to draw. The preview shows solid sides that fade out at all eight exits, and none of their floors has a `data-covered` mark.
- **Exit z0c2:** a hairline seam across the way at y 1022 is gone. The floor past the exit (`floor-47`) now starts on the same two points as the map's floor.

The rest of the drawing is unchanged. The checks report what they did before: four open cavern lines, four tiny floor pieces, the hall gates without a line, and seven short drops of up to 2 yalms at the stairs and the hall at (1553,1160).

### Unsure

- In the 3D view, overturned mine carts and crates lie across this tunnel at about (834,1406), and people get no further. The remark asks for the line at the end of the ground, so the tunnel behind the carts stays, in full strength. By the style guide's rule for a heap that fills a way, the line could stand at the carts instead. That is a question for an editor.

'''
s=s.replace('# Newton Movalpolos, map 12/0\n\n',new,1)
s=s.replace('- The tunnel end at (800,1438): it is left open, though no exit is known there.','- The tunnel end at (800,1438): it was left open then; closed since 2026-12-31.')
open(p,'w').write(s)
