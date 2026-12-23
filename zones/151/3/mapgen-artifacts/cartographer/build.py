import re
def wave(start, ctr, end):
    s=f"L{start[0]},{start[1]}"
    for i,c in enumerate(ctr):
        n=end if i==len(ctr)-1 else tuple(round((a+b)/2) for a,b in zip(c,ctr[i+1]))
        s+=f" Q{c[0]},{c[1]} {n[0]},{n[1]}"
    return s
E1=[(1008,1102),(1012,1110),(1024,1099),(1036,1110),(1048,1099),(1060,1110),(1066,1101),(1075,1101),(1075,1108),(1069,1118),(1077,1129),(1068,1141),(1076,1152),(1068,1163),(1077,1174),(1069,1186),(1075,1195),(1075,1202),(1067,1202)]
W1=[(980,1102),(974,1102),(974,1109),(980,1118),(972,1129),(981,1141),(973,1152),(981,1163),(972,1174),(980,1187),(974,1195),(974,1202),(981,1202),(989,1195),(1001,1205),(1012,1194),(1024,1205),(1035,1194),(1042,1202)]
e=wave((998,1102),E1,(1062,1202)); w=wave((986,1102),W1,(1050,1202))
# west side reversed, for the closed floor
def rev(start,ctr,end): return wave(end,ctr[::-1],start)
wr=rev((986,1102),W1,(1050,1202))
pool="M1009,1152 A15,15 0 1 0 1039,1152 A15,15 0 1 0 1009,1152 Z"
F='<path id="%s" class="rm-f-floor_built" data-layer="%s"%s d="%s"/>'
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'
g=[("west-passage","West Passage",[
 F%("floor-1","floor-L0",'',"M832,1114 L915,1114 L915,1050 L922,1043 L1002,1043 L1002,1069 L998,1069 L998,1102 L986,1102 L986,1069 L941,1069 L941,1130 L915,1130 L915,1126 L832,1126 Z"),
 F%("floor-2","context",'',"M832,1114 L812,1114 L812,1126 L832,1126 Z"),
 W%("wall-t8df11","M832,1114 L915,1114 L915,1050 L922,1043 L1002,1043 L1002,1069 L998,1069 L998,1102"),
 W%("wall-tf820e","M832,1126 L915,1126 L915,1130 L941,1130 L941,1069 L986,1069 L986,1102")]),
("hall","Hall",[
 F%("floor-3","floor-L0",' fill-rule="evenodd"',"M998,1102 "+e[e.index("Q"):]+" L1050,1202 "+wr[wr.index("Q"):]+" Z "+pool),
 W%("wall-t798c4","M"+e[1:]),W%("wall-t886bc","M"+w[1:]),
 '<circle id="wall-1" class="rm-s-wall_built" data-layer="walls" cx="1024" cy="1152" r="15"/>']),
("south-passage","South Passage",[
 F%("floor-4","floor-L0",'',"M1050,1202 L1062,1202 L1062,1235 L1126,1235 L1133,1242 L1133,1322 L1107,1322 L1107,1318 L1062,1318 L1062,1382 L1024,1382 L1024,1370 L1050,1370 L1050,1306 L1107,1306 L1107,1261 L1046,1261 L1046,1235 L1050,1235 Z"),
 F%("floor-5","context",'',"M1024,1370 L1004,1370 L1004,1382 L1024,1382 Z"),
 W%("wall-t6b70b","M1062,1202 L1062,1235 L1126,1235 L1133,1242 L1133,1322 L1107,1322 L1107,1318 L1062,1318 L1062,1382 L1024,1382"),
 W%("wall-t7f6b8","M1050,1202 L1050,1235 L1046,1235 L1046,1261 L1107,1261 L1107,1306 L1050,1306 L1050,1370 L1024,1370")])]
J={"wall-tf820e":"t5ddca tb25b8 t7798e tf70e7 t5b7a6","wall-t8df11":"tdd325 t98967 t1c7c2 te3559 t817df t721a9 t1fe52",
"wall-t7f6b8":"t574de ta50a6 t3bab4 t49abf tebd4e ta17e1","wall-t6b70b":"t05ec1 tc2e8f t18ef2 t98e15 t19142 t55ee3"}
g=[(i,n,[re.sub(r'id="(wall-t\w+)"',lambda m:m[0]+(' data-joined="'+" ".join("wall-"+x for x in J[m[1]].split())+'"' if m[1] in J else ''),x) for x in p]) for i,n,p in g]
t=open("out/drawing.svg").read(); t=t[:t.index("</defs>")+7]+"\n"
for i,n,p in g: t+=f'<g id="{i}" data-name="{n}">\n'+"\n".join(p)+"\n</g>\n"
open("out/drawing.svg","w").write(t+"</svg>\n")
