import json
n=lambda b,h,w:{"op":"notfloor","box":b,"h":h,"why":w}
ops=[{"op":"cut","above":3,"why":"the cave's roof, hanging roots, branches and column shafts over the floor"},
n([206,238,300,290],[-2.4,40],"backs of the ceiling rock, roots, leaning trunks and the tops of the broken columns: the highest ground, the terrace in the small chamber, ends at about -2.7 yalm"),
n([227,244,235.5,256],[-4.6,-2.4],"ceiling rock and roots low over the west tunnel, whose floor is under -8 yalm here"),
n([236.5,260,246.5,267],[-4.6,-2.4],"ceiling rock and roots over the way between the chambers, whose floor is under -7.5 yalm here"),
n([277,264,284,281.5],[-5.4,-2.4],"ceiling rock and roots over the south-east tunnel, whose floor is under -7 yalm here"),
n([261,238,268,243.6],[-11,-2.4],"ceiling rock over the way down to 68/5, whose floor is under -14 yalm here"),
n([273,281.5,300,290],[-16.6,-2.4],"ceiling rock and roots over the south-east tunnel, whose floor is under -18 yalm here"),
n([281.5,277,300,290],[-23.9,-16.6],"ceiling rock over the lower part of the south-east tunnel, whose floor is under -25 yalm here")]
json.dump({"format":"remapster-trim/2","trims":[{"name":"cave","why":"the whole cave: one floor, no way lies over another","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
