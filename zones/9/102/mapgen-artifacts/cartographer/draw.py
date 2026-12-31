p='out/drawing.svg'
s=open(p).read()
i=s.index('</defs>')+7
def ln(id,d,cls='wall_built',x=''):
    return f'<path id="{id}" class="rm-s-{cls}" data-layer="walls"{x} d="{d}"/>\n'
def g(id,name,body): return f'<g id="{id}" data-name="{name}">\n{body}</g>\n'
HW="1011,968 995,974 983,983 974,995 968,1009 966,1024 968,1039 974,1053 983,1065 995,1074 1011,1080"
HE="1037,968 1053,974 1065,983 1074,995 1080,1009 1082,1024 1080,1039 1074,1053 1065,1065 1053,1074 1037,1080"
C="1037,1268 1044,1271 1052,1278 1059,1286 1063,1296 1064,1306 1063,1316 1059,1326 1052,1334 1044,1341 1034,1345 1024,1346 1014,1345 1004,1341 996,1334 989,1326 985,1316 984,1306 985,1296 989,1286 996,1278 1004,1271 1011,1268"
NE="1139,883 1152,883 1158,885 1163,890 1165,896 1165,906"
L=lambda t:' L'.join(t.split())
SQ="928,883 928,864 864,864 864,928 928,928 928,909"
floor='M'+L(' '.join([SQ,'1011,909',HW,'1011,1268',' '.join(C.split()[::-1][1:-1]),'1037,1268',' '.join(HE.split()[::-1]),'1037,909 1139,909 1139,1088 1165,1088',' '.join(NE.split()[::-1])]))+' Z'
b=g('halls','Halls and corridors',f'<path id="floor-halls" class="rm-f-floor_built" data-layer="floor-L0" d="{floor}"/>\n')
b+=g('square-room','Square room','<path id="floor-platform" class="rm-f-floor_built" data-layer="floor-L1" d="M876,882 L903,882 L903,910 L876,910 Z"/>\n'
 +ln('wall-t456aa','M1139,883 L'+L(SQ+' 1011,909 1011,968'))
 +ln('ledge-t05667','M914,890 L903,890 L903,882 L876,882 L876,910 L903,910 L903,902 L914,902'))
b+=g('round-hall','Round hall',ln('wall-round-hall-west','M'+L(HW+' 1011,1268'))
 +ln('wall-t816fc','M'+L('1139,1000 1139,909 1037,909 '+HE+' 1037,1268')))
b+=g('south-room','South room',ln('wall-tefab0','M'+L(C)))
b+=g('east-corridor','East corridor',ln('wall-tdfcf1','M'+L(NE))+ln('wall-td755e','M1165,906 L1165,1006')
 +ln('wall-rubble','M1139,1000 L1152,1005 L1158,1010 L1165,1006','wall')
 +ln('wall-t703d0','M1139,1000 L1139,1088 L1165,1088 L1165,1006',x=' data-unreached="1"'))
open(p,'w').write(s[:i]+'\n'+b+'</svg>\n')
