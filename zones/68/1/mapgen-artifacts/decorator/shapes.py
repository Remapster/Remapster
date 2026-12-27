import subprocess
A=[("west-pond",'<path id="water.west-pond" data-layer="water" class="rm-f-pond" d="M714,1059 L716,1044 L734,1033 L742,1038 L746,1047 L745,1053 L741,1056 L735,1056 L731,1053 L727,1053 L722,1058 Z"/>')]
B='M1052,1112 L1060,1112 L1060,1116 L1064,1116 L1064,1124 L1060,1124 L1060,1128 L1052,1128 L1052,1124 L1048,1124 L1048,1116 L1052,1116 Z'
p="pit-platform"
A+=[(p,f'<path id="basin.ground" data-layer="landmarks" class="rm-f-paper" d="{B}"/>'),
    (p,f'<path id="basin.water" data-layer="landmarks" class="rm-f-pond rm-s-water_edge" d="{B}"/>')]
for n,x,y in(("nw",1040,1104),("ne",1064,1104),("se",1064,1128),("sw",1040,1128)):
    A.append((p,f'<rect id="block.{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x}" y="{y}" width="8" height="8"/>'))
for n,d in(("n","M1048,1104 L1064,1104 M1048,1108 L1064,1108"),("s","M1048,1132 L1064,1132 M1048,1136 L1064,1136"),
           ("w","M1040,1112 L1040,1128 M1044,1112 L1044,1128"),("e","M1068,1112 L1068,1128 M1072,1112 L1072,1128")):
    A.append((p,f'<path id="steps.{n}" data-layer="stairs" class="rm-s-stair" d="{d}"/>'))
for g,s in A: subprocess.run(["./mgpy","svgq.py","add",g,s],check=True)
