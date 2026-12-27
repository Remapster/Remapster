import re
p='out/drawing.svg'; s=open(p).read()
def sett(i,d=None,pit=False):
    global s
    m=re.search(r'<path id="%s"[^>]*/>'%i,s); assert m,i
    t=m.group(0)
    if d: t=re.sub(r' d="[^"]*"',' d="%s"'%d,t)
    if pit and 'data-pit' not in t: t=t.replace(' data-layer="walls"',' data-layer="walls" data-pit="1"')
    s=s.replace(m.group(0),t)
sett('wall-tab76d',pit=True); sett('wall-te738f',pit=True); sett('wall-tdad63',pit=True)
sett('wall-td8cb5','M950,1158 L950,1088 L973,1088 L973,1066 L1012,1066 L1012,1117 L986,1125 L986,1172 L973,1172 L962,1165 Z',True)
sett('wall-t2fd3c','M1101,1121 L1101,1066 L1037,1066 L1037,1118 L1059,1126 L1059,1130 L1075,1130 L1082,1123 L1092,1123 Z',True)
sett('wall-t100de','M962,1203 L973,1197 L986,1197 L986,1200 L1027,1200 L1027,1216 L1020,1222 L1020,1238 L950,1238 L950,1210 Z',True)
sett('wall-tb3fdd','M1101,1206 L1075,1206 L1075,1200 L1046,1200 L1046,1216 L1053,1222 L1053,1238 L1101,1238 Z',True)
sett('wall-td8250','M962,1165 L962,1203')
sett('wall-td7e3b','M1092,1123 L1090,1139 L1092,1156')
sett('wall-td693a','M1101,1171 L1101,1206')
open(p,'w').write(s)
