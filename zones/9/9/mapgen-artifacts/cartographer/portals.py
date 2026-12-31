import re
p='out/drawing.svg';t=open(p).read()
head=t[:t.index('<g id="round-hall"')]
F='<path id="%s" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'
C='<path id="fade-%s" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M%d,%d L%d,%d L%d,%d L%d,%d Z"/>'
def old(i): return re.search(r'<path id="wall-%s".*?/>'%i,t)[0]
def w(i,d): return '<path id="wall-%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'%(i,d)
def c(i,x0,x1,y0,y1): return C%(i,x0,y0,x1,y0,x1,y1,x0,y1)
g={}
g['north-wing','North Wing']=[
 F%('floor-2','M966,838 L1018,838 L1018,851 L1030,851 L1030,838 L1082,838 L1082,851 L1136,851 L1136,877 L1082,877 L1082,915 L1136,915 L1136,941 L1082,941 L1082,954 L1030,954 L1030,877 L1018,877 L1018,890 L1005,890 L1005,928 L979,928 L979,890 L966,890 Z'),
 c('north-s',979,1005,928,976),c('north-e1',1136,1184,851,877),c('north-e2',1136,1184,915,941),
 *map(old,['t3a3b4','t0b08e','te1251','t9de65','te88dd']),
 w('t3ec67','M1082,851 L1136,851'),w('tbc29f','M1082,877 L1136,877'),w('t306ff','M1136,915 L1082,915'),w('t1439c','M1082,941 L1136,941'),
 w('t6bbbf','M979,928 L979,890'),w('t9ac5f','M1005,928 L1005,890')]
g['east-wing','East Wing']=[
 F%('floor-3','M1158,966 L1210,966 L1210,1018 L1197,1018 L1197,1030 L1210,1030 L1210,1082 L1197,1082 L1197,1136 L1171,1136 L1171,1082 L1133,1082 L1133,1136 L1107,1136 L1107,1082 L1094,1082 L1094,1030 L1171,1030 L1171,1018 L1158,1018 L1158,1005 L1120,1005 L1120,979 L1158,979 Z'),
 c('east-w',1072,1120,979,1005),c('east-s1',1107,1133,1136,1184),c('east-s2',1171,1197,1136,1184),
 *map(old,['td03ff','ta58d6','t81c3a','t38603','te5044']),
 w('t48aaa','M1197,1082 L1197,1136'),w('t94e23','M1107,1082 L1107,1136'),w('taf0f8','M1171,1082 L1171,1136'),w('tde757','M1133,1136 L1133,1082'),
 w('t2e7f2','M1120,979 L1158,979'),w('td9078','M1120,1005 L1158,1005')]
g['west-wing','West Wing']=[
 F%('floor-4','M838,966 L851,966 L851,912 L877,912 L877,966 L915,966 L915,912 L941,912 L941,966 L954,966 L954,1018 L877,1018 L877,1030 L890,1030 L890,1043 L928,1043 L928,1069 L890,1069 L890,1082 L838,1082 L838,1030 L851,1030 L851,1018 L838,1018 Z'),
 c('west-n1',851,877,864,912),c('west-n2',915,941,864,912),c('west-e',928,976,1043,1069),
 *map(old,['t23ecc','tb6a0d','td37df','tbf25f','t691fa']),
 w('t95d9d','M851,966 L851,912'),w('t2aadc','M877,966 L877,912'),w('t916bd','M915,912 L915,966'),w('t35c8b','M941,912 L941,966'),
 w('tfe485','M890,1043 L928,1043'),w('t84998','M890,1069 L928,1069')]
open(p,'w').write(head+''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(*k,'\n'.join(v)) for k,v in g.items())+'</svg>\n')
