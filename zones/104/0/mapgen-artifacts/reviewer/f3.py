import json
p='out/review-delta.json'; d=json.load(open(p))
d['new'].append({"role":"cartographer","cell":"H-12/a1","box":[980,1480,1012,1492],"ids":["floor-1","wall-tb1474"],"severity":"low","category":"missing","title":"A rock step west of Vadout Brook has no ledge",
"text":"From the wall wall-tb1474 at about 981,1481 a rock step runs east to about 1010,1484. At x 998 the height map rises from 10.2 yalms at y 1486 to 12.6 at y 1487, the high ground south of it; the texture shows the rock and barriers.geojson has it as a face. W-05 asks for a line on a drop over 1 yalm. Right: one ledge from the wall along the seam by about 986,1484 and 998,1487 to where the step falls under half a yalm near 1010; the ground east of it stays open, people walk round there. The trunk of tree-41 stands on this line, so the decorator may have to move it a little."})
c=d['coverage']
c['G-12']="way to Davoi open and fading, its two rows of posts leave the middle free, arrow and name clear"
c['H-12']="a rock step at 998,1486 has no ledge (new finding, low); dead-end tunnel dashed and closed as handed on, brook and log fine"
c['J-12']="river's end closed as on the game map, Tisaret River name clear"
d['remarks']={"cartographer:"+k:v for k,v in {
"spring-cave-covered":"followed","la-theine-road-open":"followed","outpost-plateau-ledge":"followed","west-shelf-ledge":"followed","south-plateau-ledge":"followed","west-terrace-ledge":"followed","ridge-strip-unreached":"followed","southeast-bank-ledge":"followed","crystal-chain-walls":"followed"}.items()}
d['remarks']["decorator:crystal-ridges-as-chains"]="followed"
d['summary']="All ten changed remarks are in the finished map: the new ledges reach their walls, both exits read right and the three crystal chains stand in place of the single crystals. The map can be used and every exit is open and named. Two things are clearly wrong: a gap drawn through the ridge south of Spore Hollow, and the missing ledges along the sunken trail; one small ledge at Vadout Brook is missing too."
json.dump(d,open(p,'w'),indent=1)
