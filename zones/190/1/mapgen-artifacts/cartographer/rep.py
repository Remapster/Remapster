p='out/report.md'; s=open(p).read()
s=s.replace("First drawing. There were no remarks and no findings.\n","""There were no remarks. The drawing of the run of 2026-12-27 was kept, with two findings answered.

## Changed in this run
- F004: the platform with the passage to 190/2 has a stairwell line on three sides, open to the north. Its place comes from the stair of 190/2 seen from above in 3D: x 952 to 965, y 1240 to 1253. The finding had about 1254 for the south side.
- F002: the laid floor of the three court stairs ends at the court wall, and the caves' ground reaches it. The pale strips are gone.
""")
s=s.replace("- The platform with the passage to 190/2: the data has a closed slab over the stair of map 190/2, so no opening is drawn.","- The passage to 190/2: the texture and the 3D view of this map show a closed slab there, and the drawing now shows an opening. No dashed way runs on south under the court, unlike at the other three stairs, because that floor belongs to map 190/2.")
open(p,'w').write(s)
