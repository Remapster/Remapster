import math
def arc(c,p,q,step=20,r=56):
    """points clockwise on screen strictly between p and q"""
    a=math.degrees(math.atan2(p[1]-c[1],p[0]-c[0])); b=math.degrees(math.atan2(q[1]-c[1],q[0]-c[0]))
    while b<=a: b+=360
    n=max(1,round((b-a)/step))
    return [p]+[(round(c[0]+r*math.cos(math.radians(a+(b-a)*i/n))),round(c[1]+r*math.sin(math.radians(a+(b-a)*i/n)))) for i in range(1,n)]+[q]
N,M,S=(960,832),(1088,1088),(896,1152)
# west room, walked from its south door jamb round to the north one
def wroom(cy): return [(x,cy+d) for x,d in [(884,6),(875,7),(867,10),(867,17),(858,19),(849,17),(849,10),(841,9),(839,0),(841,-9),(849,-10),(849,-17),(858,-19),(867,-17),(867,-10),(875,-7),(884,-6)]]
def eroom(cy): return [(2048-x,2*cy-y) for x,y in wroom(cy)]
outer=[(1171,1216),(1172,1232),(1176,1256),(1175,1268),(1168,1280),(1152,1291),(1141,1301),(1125,1303),(1104,1299),(1072,1299),(1045,1303),(1028,1299),(1014,1282),(1003,1270),(1001,1252),(1005,1230),(1005,1217),(1009,1212),(1009,1138),(1016,1119)]
outer+=arc(M,(1033,1104),(1042,1058))+[(1050,1051),(1043,1041),(1034,1039),(928,1039),(916,1043),(911,1053),(911,1078),(909,1086),(909,1093),(906,1099)]
outer+=arc(S,(921,1102),(871,1102))+[(886,1099),(883,1093),(883,1086),(881,1078),(881,1070)]
outer+=wroom(1056)+[(881,1042),(881,1006)]+wroom(992)+[(881,978),(881,882),(887,873),(889,862)]
outer+=arc(N,(906,850),(978,779))+[(990,761),(1006,753),(1126,753),(1143,763),(1157,777),(1168,798),(1168,850)]
outer+=eroom(864)+[(1168,878),(1168,914)]+eroom(928)+[(1168,942),(1168,1036),(1161,1046),(1159,1058)]
outer+=arc(M,(1143,1075),(1062,1138))+[(1051,1125),(1042,1134),(1039,1144),(1039,1212),(1043,1217),(1044,1232),(1048,1252),(1058,1256),(1073,1260),(1101,1260),(1124,1255),(1128,1250),(1129,1241),(1133,1230),(1133,1216)]
inner=[(911,886),(911,993),(916,1003),(927,1009),(1042,1009),(1056,1016)]
inner+=arc(M,(1070,1034),(1114,1038))+[(1125,1051),(1131,1044),(1137,1034),(1137,798),(1133,788),(1123,783),(1013,783),(1004,788),(997,795)]
inner+=arc(N,(1006,800),(934,882))+[(923,869),(915,877)]
ctx=[(1133,1216),(1171,1216),(1167,1211),(1167,1176),(1137,1176),(1137,1211)]
d=lambda p:'M'+' L'.join(f'{x},{y}' for x,y in p)
new=f'''<g id="halls" data-name="Halls and ramp">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d(outer)} Z {d(inner)} Z M861,1152 A35,35 0 0 1 931,1152 A35,35 0 0 1 861,1152 Z"/>
<path id="floor-3" class="rm-f-floor_built" data-layer="floor-L0" d="M861,1152 A35,35 0 0 1 931,1152 A35,35 0 0 1 861,1152 Z"/>
<path id="wall-tb7da6" class="rm-s-wall" data-layer="walls" d="{d(outer)}"/>
<path id="wall-te8125" class="rm-s-wall" data-layer="walls" d="{d(inner)} Z"/>
</g>
<g id="passage-177-1" data-name="Passage to map 1">
<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="{d(ctx)} Z"/>
</g>
'''
s=open('out/drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'+new+'</svg>\n'
open('out/drawing.svg','w').write(s); print(len(outer),len(inner))
