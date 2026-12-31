import re
p='out/drawing.svg';s=open(p).read()
def d(i,new=None,sub=None):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%i,s);assert m,i
    v=new if new else m[2]
    for a,b in (sub or []):
        assert v.count(a)==1,(i,a,v.count(a));v=v.replace(a,b)
    s=s[:m.start(2)]+v+s[m.end(2):]
# F005
d('wall-28','M851,1101 L844,1106 L843,1109'); d('wall-30','M746,1107 L753,1105 L756,1101')
# F006
d('floor-19',sub=[(' L847,1139 L844,1146 L844,1159 L843,1159 L843,1160 L844,1166',' L848,1139 L847,1147 L845,1156 L845,1160 L845,1166')])
# F004: the mouth at x 746
d('floor-35','M746,1065 L746,1075 Z')
s=re.sub(r'<path id="floor-35"[^>]*/>\n','',s)
d('floor-33','M746,1065 L743,1067 L737,1068 L725,1068 L725,1076 L737,1076 L741,1075 L746,1075 Z')
d('wall-49',sub=[(' L743,1067 L737,1068',' L746,1065')]); d('wall-50',sub=[('M737,1076 L741,1075 L744,1075 L750,1075','M746,1075 L750,1075')])
# F003: middle floor without a gap, its walls hidden under the high way
d('floor-26','M844,1183 L845,1188 L843,1192 L842,1195 L852,1195 L851,1193 L852,1190 L853,1183 L853,1177 L851,1170 L850,1168 L850,1176 L843,1176 Z')
d('wall-35','M841,1198 L844,1205 L844,1217 L842,1222')
d('wall-41',sub=[(' L851,1193 L852,1190 L853,1183','')])
s=s.replace('<path id="wall-35"','<path id="wall-60" class="rm-s-wall" data-layer="walls-hidden" d="M844,1185 L845,1188 L843,1192 L841,1198"/>\n<path id="wall-61" class="rm-s-wall" data-layer="walls-hidden" d="M853,1185 L852,1190 L851,1193 L852,1194"/>\n<path id="wall-35"')

d('wall-49',sub=[(' L746,1065',' L746,1065 L741,1067 L734,1068'),('M852,1183 L852,1181','M854,1186 L852,1181')])
d('wall-50',sub=[('M746,1075 L750,1075','M734,1076 L741,1076 L746,1075 L750,1075'),(' L844,1178 L844,1183',' L844,1178 L844,1182 L843,1186')])
d('floor-33','M746,1065 L741,1067 L734,1068 L727,1068 L727,1076 L741,1076 L746,1075 Z')
d('floor-42',sub=[(' L844,1183 L852,1183 L852,1181',' L844,1182 L843,1186 L854,1186 L852,1181')])
d('floor-34','M843,1186 L845,1189 L843,1193 L842,1198 L852,1198 L852,1190 L854,1186 Z')
d('wall-35',sub=[('M841,1198 L844,1205','M842,1200 L844,1205')])
d('wall-41',sub=[(' L861,1196 L852,1194',' L861,1196 L856,1195')])
d('wall-60','M843,1193 L841,1198 L842,1200'); d('wall-61','M852,1193 L852,1194 L856,1195')
open(p,'w').write(s)
