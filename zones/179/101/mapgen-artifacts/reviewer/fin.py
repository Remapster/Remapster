import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and reads well: ring, bridges, platform, arena, ramp and four corridors match the heights and textures, all walls join, and both drops have their ledge and arrow. One low finding: upper and lower floor have the same tone."
d['new']=[{"role":"cartographer","cell":"H-5/c2","box":[832,606,1216,1150],"ids":["floor-1","floor-4"],"severity":"low","category":"readability",
"title":"The ring and the arena have the same tone, 11 yalms apart",
"text":"The ring and north corridor (floor-1, 8.5 yalms) look exactly as high as the arena (floor-4, -2.5 yalms). ./mg tone shows why: no heights are set, so one step of tone is 15 yalms and the whole map lies within one. Only the ledges and arrows at the two bridges tell that the gallery lies above. Right would be a ring a shade lighter than the arena (H-01, H-02), by setting the lowest, main and highest height with mg tone. Keep the slight change of the ramp (-2.5 to 0) even, and no floor as dark as the pits. Also in: G-5, I-5, G-6, H-6, I-6, G-7, I-7, H-8."}]
json.dump(d,open(p,'w'),indent=1)
