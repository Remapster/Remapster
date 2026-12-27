s=open('out/report.md').read()
i=s.index('## Checks')
s=s.replace('# Ghelsba Outpost, map 140/1, r0\n\nFirst drawing. No findings and no feedback to answer.','''# Ghelsba Outpost, map 140/1, r1

## Changed in r1
- F004: the ledge below the west camp runs on to the plateau's edge.
- F003: the plateau's tongue at its south-east corner is drawn, on the upper level.
- F001: the two rock spurs have a line all round, as on the game map. Their floor stays, because the data lets people climb there.
- F002: the side of the path to the west plank bridge is a wall up to its corner.
- Found by myself: in r0 the edge of the round hill ran across the ends of both hanging bridges and closed them. It is now open there.
- Found by myself: the tunnels' dashed lines under the plateau, the round hill and the upper path are now in walls-hidden. They look nearly the same, and no longer count as walls across the floor above.''')
i=s.index('## Checks');j=s.index('## Unsure')
s=s[:i]+'''## Checks
- `svgq reach`: every exit can be reached; five islands are meant, see the handoff. The way to Fort Ghelsba leads over the upper path, the hanging bridges and the plateau.
- `svgq lint`: three loose ends, all meant: the ridge in the low ground and the river's west end.
- `measure drops`: no undrawn drop beside walked floor over 3.1 yalm, apart from those with a line just off. I read only the tallest of the list.

'''+s[j:]
k=s.index('- The mounds at (740,936)')
s=s[:k]+'- Whether the line round the two spurs should be open on the side where people climb. It is closed, as on the game map.\n'
open('out/report.md','w').write(s)
