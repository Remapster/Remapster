import subprocess
def add(area,s): subprocess.run(["./mgpy","svgq.py","add",area,s],check=True)
add("north-court",'<path id="hut.rm" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M865,825 L874,828 L879,838 L874,848 L865,852 L856,848 L851,838 L856,828 Z"/>'.replace("hut.rm","hut"))
add("north-court",'<circle id="hut-roof" data-layer="landmarks" class="rm-s-decoration" cx="865" cy="838" r="5"/>')
P={"north-court":[(937,791,14,5),(921,812,5,13),(921,966,5,13),(809,855,13,5),(812,930,13,5),(1098,791,13,5),(1122,812,5,13),(1124,970,5,13),(1095,994,13,5)],
"south-court":[(876,1112,13,5),(855,1129,5,13),(857,1159,5,13),(873,1188,13,5),(970,1111,13,5),(995,1132,5,13),(996,1162,5,13),(967,1186,13,5)]}
i=0
for a,l in P.items():
  for x,y,w,h in l:
    i+=1
    add(a,f'<rect id="plank-{i}" data-layer="decorations" class="rm-f-canopy rm-s-decoration" x="{x}" y="{y}" width="{w}" height="{h}"/>')
