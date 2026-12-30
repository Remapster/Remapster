p='out/report.md'; t=open(p).read()
a=t.index('# Halvung'); b=t.index('## What is drawn')
new='''# Halvung 62/1, regeneration, round r0

## This round

The drawing goes on from the last run's. Seven things changed.

- tunnel-steps, done: a ledge from wall to wall at E-7 (`ledge-75`), B-7 (`ledge-76`) and H-5 (`ledge-77`).
- tunnel-steps-m6-g12, done: the same at M-6 (`ledge-78`) and G-12 (`ledge-79`).
- Each ledge ends on the wall points the remarks name and bends a little, by 1 or 2 px, with the upper edge in the height map. The decorator is told that each needs a red arrow, and which way it points.
- E-7, the way to 62/2: its sides are dashed now. The 3D view shows rock closed over it, as at B-7.
- E-7: a pale hairline in the floor where that way begins is closed.

I looked for the same step elsewhere. The drops of 4 to 5 yalms across a tunnel in `stops.geojson` are these five and no more. The drops of 1.6 to 2.1 yalms at D-7, F-10, H-10 and G-13 are rims along the foot of the walls; they get no line.

'''
t=t[:a]+new+t[b:]
t=t.replace('''- Whether people can stand on the lava. The data says so; nobody has checked in the game. It is drawn as a pit, which says that nobody can.
''','''- Only the step at E-7 was tried in the game. The other four rest on the remarks and on the height map, which shows the same sharp step.
''')
open(p,'w').write(t)
