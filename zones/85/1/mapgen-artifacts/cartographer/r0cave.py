p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
def line(i):
    r=[l for l in s.split('\n') if 'id="%s"'%i in l]; assert len(r)==1; return r[0]
west="538,1088 538,1103 534,1118 507,1120 496,1123 487,1131 480,1150 481,1164 489,1175 508,1183 523,1186 532,1173 537,1169 555,1181 561,1183 577,1183 586,1179 603,1189 603,1220 605,1227 612,1237 604,1255 596,1266 594,1271 595,1299 598,1311 606,1314 617,1312 617,1299 622,1279 628,1265 629,1251 627,1243 615,1217 611,1204 618,1190 610,1173 603,1158 601,1142 603,1134 608,1128 616,1125 634,1126 645,1126 651,1123 660,1116 679,1124 693,1133 707,1133 720,1140 736,1140 742,1139 758,1131 768,1126".split()
north="551,1088 554,1114 554,1126 565,1130 587,1123 607,1114 616,1110 627,1115 642,1113 666,1101 676,1099 690,1101 701,1106 715,1107 729,1116 748,1124 758,1117 768,1113".split()
bank="551,1088 543,1062 560,1057 566,1057 571,1063 565,1052 558,1050 550,1056 536,1056 530,1053 527,1059 530,1070 538,1078 538,1088".split()
assert 'M'+' L'.join(bank)+' Z' in line('floor-5')
ring=north[::-1]+bank[1:]+west[1:]
house="M518,1161 L501,1161 L501,1135 L518,1135 Z"
f3=line('floor-3'); a="L768,1113 L768,1126 "; assert f3.count(a)==1
n=f3.replace(a,' '.join('L'+q for q in ring)+' ')
n=n.replace(' Z"/>',' Z '+house+'"/>'); assert n!=f3
rep(f3,n)
for i in ('floor-5','floor-24','floor-25'): rep(line(i)+'\n','')
w=lambda i,c,d:'<path id="%s" class="%s" data-layer="walls" d="%s"/>\n'%(i,c,d)
g='<g id="west-cave" data-name="West cave">\n'+w('wall-tcbc32','rm-s-wall','M'+' L'.join(west))+w('wall-te0eb9','rm-s-wall','M'+' L'.join(north))+w('wall-t3b4d9','rm-s-wall_built',house)+'</g>\n'
rep('<g id="pond-yard"',g+'<g id="pond-yard"')
for i in (66,67,68,69):
    l=line('wall-%d'%i); assert ' data-pit="1"' in l; rep(l,l.replace(' data-pit="1"',''))
rep('data-name="North pit"','data-name="North pond"')
rep('M1043,909 L1043,930 L1044,945"/>','M1043,911 L1043,930 L1044,945"/>')
rep('L671,1044 L689,1042"/>','L671,1044 L687,1042"/>')
rep('L738,1043 L753,1042"/>','L738,1043 L751,1042"/>')
rep('M909,1069 L930,1069 L945,1068"/>','M911,1069 L930,1069 L945,1068"/>')
open(p,'w').write(s)
