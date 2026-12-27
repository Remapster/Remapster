import json
new=[{"map":"198/16","role":"cartographer","cell":"F-7/b4","box":[718,916,740,944],"ids":["floor-1","floor-2","floor-3"],
"severity":"medium","category":"missing","title":"The eight pits are not drawn, though map 198/15 draws its five",
"text":"Map 198/15 draws its cracks in the ground as pits (wall-1 to wall-5 there, data-pit, about 4.5 yalms deep and 22 to 25 square yalms). The same cracks on this map are plain floor, so a player who walks from one map to the other sees them on one only. The texture shows each as a black opening and the heightmap a drop. Six are like those of 198/15, floor about -20, bottom -24.6: near (1011, 564) and (1035, 563) in H-4, (947, 628) and (948, 651) in G-5, (948, 1163) in G-9, (1419, 1011) in K-8. Two are deeper, bottom -28.4, and lie across most of a tunnel: near (729, 931) in F-7, about 723 to 734 by 924 to 938, and near (1305, 995) in J-8. No floor lies below them on any map, so they are pits (W-12), not holes. Right: each a small closed rm-s-wall with data-pit=\"1\", in the shape of its opening in the texture and cut out of its floor, drawn as on 198/15. At the two in the tunnels the walkable floor runs on past them: keep the outline to the opening itself, so that the tunnel does not read as closed. Also in: H-4, G-5, G-9, K-8, J-8."},
{"map":"198/16","role":"cartographer","cell":"F-7","box":[600,860,760,980],"ids":["wall-t70a1e"],
"severity":"low","category":"design","title":"The cave walls are smoother than those of 198/15",
"text":"The rock is the same on both maps, but the walls here run in long, even curves, while those of 198/15 keep small bends and corners (compare its wall-tfe823 round (680, 924) with wall-t70a1e here). The game map draws both maps with the same uneven edge. Side by side they do not look drawn by one hand (Z-01). Right: where the traced walls have a clear bend of 1.5 yalms or more that is rounded off here, let the line follow it, as 198/15 does. Nooks smaller than that stay out."}]
d={"format":"remapster-review-delta/1","summary":"The three maps fit together: all nine passages are open on both sides and their walls meet at the same px, and the names are the same. Map 198/16 leaves out eight pits of the kind that 198/15 draws, and its walls are smoother. Map 198/14 has no finding.","new":new,"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone 198, zone review r0

All nine passages were followed from both sides: open on both maps, walls at the same px. No floor is missing from every map or drawn on two. Two findings, both for the cartographer of 198/16: eight pits not drawn (medium), walls smoother than on 198/15 (low).

## What I am unsure of

- **The pits in the two tunnels of 198/16**, near (729, 931) and (1305, 995). The walkable floor runs across them, as it does across the pits of 198/15, so the data does not say whether people can fall in or walk over. The 3D pictures did not settle it. Someone who knows the zone may.
- **How smooth the walls should be.** 198/15 and 198/16 differ, and each alone follows the style guide. I took 198/15 as the measure because the game map is uneven on both.
- **The title of 198/14** has no "Map #" line, while 198/15 and 198/16 have #1 and #2. Its `exits.json` has no number. The numbering is under discussion (E-04), so this is no finding.
- **The red arrows** at the drops (three on 198/15, one on 198/16) are longer than the tunnels are wide, and their heads lie over a wall line. They are alike on both maps and the stencil has a set size, so this is no finding.
""")
