import json
led="The ledge there stands on a brick wall top with a hollow 4 to 5 yalm deep on one side."
c={
"S1":"The cave mouth at H-4 is closed; wall-133 and wall-137 meet and follow the cliff in the heights and the texture. Nothing is left behind it.",
"S2":"The ruin, its covered ways, stairs and arrows are gone and the data shows sand there. ledge-t16a86 is right: "+led+" The ledge at the ruin's west entrance (E-6/d3) is gone though the platform still stands: see the finding.",
"S3":"The ruin and its covered way are gone, open sand in the data. ledge-t1098b is right: "+led,
"S4":"The hall and the covered way to the north are gone, open sand in the data. ledge-t36183 is right: "+led+" The loose stones are small and not on the game map.",
"S5":"The cliffs are as in the original and match the heights. The ruin, its arrow and the covered way through the cliff at J-7 are gone, the wall runs through. ledge-t91b79 is right: "+led,
"S6":"The cave mouth at K-5/L-5 is closed; wall-137 and wall-139 meet and follow the cliff in the heights and the texture. The maw stands on open floor.",
"S7":"The central court, its pit and the covered ways are gone, open sand in the data. ledge-t36183, ledge-t6c6f1 and ledge-t80ee6 are right: each has a hollow about 5 yalm deep on one side.",
"S8":"The ruin is gone, open sand in the data. The three ledges stand at real drops of 4 to 5 yalm. The ledge at the entrance I-7/d4 is gone though the platform still stands: see the finding.",
"S9":"The cave mouth at K-7 is closed; wall-136 and wall-138 meet and follow the cliff in the heights and the texture.",
"S10":"The cave mouth at M-8 is closed; wall-138 and wall-139 meet and follow the cliff. The join with wall-29 is as in the original.",
"S11":"The ruin, its covered ways and arrows are gone, and wall-133 is closed where they went under it. ledge-tbada6 is right: "+led+" The ledge at the entrance C-10/d4 is gone though the platform still stands: see the finding.",
"S12":"The ruin, its covered ways and arrows are gone, open sand in the data. ledge-t2e411 and ledge-t80ee6 are right. The ledge at the entrance G-9/b3 is gone though the platform still stands: see the finding.",
"S13":"The cave mouth at H-10 is closed; wall-135 and wall-136 meet and follow the cliff in the heights and the texture.",
"S14":"The ruin and its covered way south are gone, the cliff runs through. ledge-te9f78 is right: "+led+" The paved entrance at J-9/b1 has no line; the original draws none there either.",
"S15":"The ruin and its covered way south are gone and wall-142 is closed. ledge-t221bd stands at a drop of about 4 yalm. The natural cave on the west side and the red arrow stay, and the heights bear both out. The point added to wall-134 at (465,1402) keeps the marker conflux 8 off the line.",
"whole":"Beside the original only the ruins, their covered ways, the five cave mouths and the exit names are gone. Cliffs, Revelation Rock, both waters, palms and the three names are as on the game map. The walkable floor shows no way, water or building that no spot covers. The map has no exit arrows; its one way out, the maw at L-5, is a marker."}
f={"role":"cartographer","cell":"E-6/d3","box":[672,774,685,795],"ids":["ledge-1","ledge-2","ledge-3","ledge-4"],"severity":"low","category":"missing",
"title":"Four ledges at the old ruin entrances are gone, but their drops are still there",
"text":"The original has a short ledge behind the entrance of four ruins: ledge-1 at E-6 (675,777) to (682,792), ledge-2 at I-7 (1187,937) to (1194,952), ledge-3 at G-9 (867,1161) to (874,1176) and ledge-4 at C-10 (419,1321) to (426,1336). They went out with the ruins. In this map's own data the paved platform with its broken walls still stands at all four, and its back edge is where those ledges ran: at I-7 the ground goes from -0.8 to 1.5 yalm within 2 px at (1187,944), at C-10 from 7.1 to 9.1 yalm at (420,1328). The 3D views from (700,784) and (445,1326), looking west, show the platforms. W-05 asks for a line there, and the smaller wall tips in the same sand have one. Right would be the four ledges back in the place and shape of the original. Also in: I-7, G-9, C-10."}
d={"format":"remapster-review-delta/1",
"summary":"The map shows the desert of its original with the ruins filled with sand and every cave mouth closed, as the data has it. The three stretches of desert edge taken over from 125/0 lie at the foot of the cliff in this map's own data. One low finding: four short ledges at the old ruin entrances were taken out though their drops are still there.",
"remarks":{"cartographer:desert-edge-from-125":"followed: all three stretches were measured in this map's data; it shows the wider desert, so the lines from 125/0 stay for wall and floor",
"reviewer:desert-edge-from-125":"followed: checked each stretch in the heights and the texture. D-10 (wall-140): at y 1310 the ground goes from 11 to 18 yalm at x 525 to 527, on the line. E-12 (wall-134): the line runs along the cliff foot in the texture, with sand at 7 to 10 yalm inside and 15 to 20 behind. F-9 (wall-133): 9 yalm at (761,1186) inside, 18 at (753,1186) behind. floor-1 follows the same lines. The old lines would have cut off open sand."},
"coverage":c,"new":[f],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 218/0, Abyssea - Altepa

One finding, low. All 15 spots and the whole map were compared with the original, the data and the game map.

## Remark desert-edge-from-125

This map's own heights and texture show the wider desert at all three places, so the lines from 125/0 are right: D-10 (wall-140), E-12 (wall-134), F-9 (wall-133). floor-1 follows them.

## Routes

- The maw (L-5) west to Revelation Rock: K-5, K-6, J-6, I-7. Clear, no line across.
- The maw south to M-8: L-6, M-7. Clear; the bays at K-7, M-7 and M-8 end at closed cliff.
- Revelation Rock to H-4, J-9 and H-10: closed bays, no way on. The short ledges on the way are real drops that people walk round.
- Revelation Rock to Scorchvale: G-9, F-10, F-11, E-11. Clear.
- Scorchvale to the Oasis of Hubol: by D-10 on the west and E-10 on the east of the big hill. Clear.
- Scorchvale to the high plateau: only by the covered way at C-11 and C-12; back down by the red arrow at D-11.
- F-12: the short covered way ends at rock, as in the original.

## Unsure of

- **The four ledges of the finding** (E-6, I-7, G-9, C-10). The last review let them stay out, as the game map does not show them. The original has them and the platforms still stand here, so I raised it, as low: the edges are only 1 to 2.3 yalm high.
- **The ten short ledges in the open sand.** They look like stray ticks at full size and the game map does not show them. Each stands at a hollow 4 to 5 yalm deep, more than the 2 yalm in the cartographer's handoff, so W-05 asks for them. An editor may prefer the sand empty.
- **The paved entrances at J-9 and D-11** have drops of about 2 yalm too. The original has no line there, so I did not raise them.
""")
