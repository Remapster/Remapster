import json
s=open('out/drawing.svg').read()
old="M830,809 L835,811 L836,816 L829,820 L828,825 L824,826 L823,820 L828,818 L829,815 L828,813 L822,814 L819,812 L818,808 L820,801 L827,800 L830,804 Z"
new="M821,799 L827,799 L831,803 L836,811 L836,816 L829,825 L824,826 L822,820 L817,810 L818,803 Z"
assert s.count(old)==2; open('out/drawing.svg','w').write(s.replace(old,new))
H=[
 dict(id="no-exits-one-floor",**{"for":["reviewer"]},text="The zone has no exits, so svgq reach calls the whole map an island. It is one floor, all of it joined.",applies_to={"box":[470,370,1550,1740]},meant=True),
 dict(id="line-at-the-rock-foot",**{"for":["reviewer"]},text="The walls are my own lines, not copies of traced ones: one unbroken line along the foot of the steep rock, measured from the height map and set where the traced foot lines run. The traced lines along the tops of the cliffs and the straight tile edges are left out on purpose, so many traced lines and drops show as not drawn. The tallest of the remaining drops are cliffs behind the wall, tile edges and tree crowns.",applies_to={"box":[470,370,1550,1740]}),
 dict(id="hills-of-the-valley",**{"for":["decorator","reviewer"]},text="The four hills in the valley are closed outlines round land nobody walks on: (736, 960), (932, 849), (1248, 671), (1408, 720). The game map draws them as open brown arcs, two to four in one hill. They need hill stencils inside to read as hills.",applies_to={"box":[675,580,1435,1020]}),
 dict(id="boulders",**{"for":["decorator","reviewer"]},text="Small closed outlines in the valley are boulders about 5 to 9 yalms high, not holes: (929, 670), (827, 812, three rocks in one outline), (650, 1030), (678, 1174) and (950, 1594). The game map does not draw them. Rock stencils would make them clear.",applies_to={"box":[640,655,960,1600]}),
 dict(id="roads",**{"for":["decorator"]},text="The pale roads of the game map lie on the texture map in the same places; they are not in the drawing.",applies_to={"box":[650,480,1400,1310]}),
 dict(id="martello-on-rock",**{"for":["decorator","reviewer"]},text="Three martello markers of the brief lie outside the drawn floor: (532, 928) by 11 px, (974, 866) by 10 px and (1423, 877) by 1 px. The first two points are on steep rock, and I saw no tower there in 3D, so the walls stay on the rock foot. Place these icons on the floor beside them: the nearest spots 6 px inside the wall are (515, 927), (990, 865) and (1418, 882).",applies_to={"box":[520,855,1435,940]}),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
