s=open('out/report.md').read()
i=s.index('The routes south of the cave'); j=s.index('- The low channel')
open('out/report.md','w').write("""# Review r1, map 42/2

No new finding, and F001 is fixed: the four cave tunnels end in a wall where an unseen wall stops people coming from the cave, and nothing is drawn behind.

## Routes

- Cave (H-6) to the north-west tunnel, by H-5 and G-5: raised in r0 as F001; now closed by wall-43.
- Cave to the south-west tunnel, by H-6 and G-6: the same, closed by wall-46.
- Cave to the north-east tunnel, by I-5: the same, closed by wall-44.
- Cave to the south-east tunnel, by I-6: the same, closed by wall-45.
- Cave south to the ring round the bridge, by H-7, I-7, H-8 and I-8: open all the way, nothing to raise.

"""+s[i:j].replace("and did not walk them again","in r0 and did not walk them again").split("- `reachable")[0]+"""- `reachable.geojson` counts the four tunnels as reached on foot, and does not say how. The cartographer and I found no way past the unseen walls, but only a try in the game would settle it. If people do get in, the tunnels belong back on the map.
"""+s[j:])
