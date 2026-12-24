MOUTHS=[box(770,1217.5,797,1224.5)]
PIECES=[]
# the ways past the exits
PIECES.append(('west-road','rm-f-floor_field','context',ring(ctx[0].exterior)))
PIECES.append(('mhaura-mountains','rm-f-floor_field','context',ring(ctx[1].exterior)))
SH=[(766,733),(761,723),(752,714),(744,709),(736,707.5)]
def band(p,w): return rnd(LineString(p).buffer(w,cap_style='flat',join_style='round',resolution=3).simplify(.6).exterior.coords)
PIECES+=[('north-hills','rm-f-paper','floor-L0',band(SH,5)),('north-hills','rm-f-floor_field','context',band([(736,707.5),(726,709),(719,702),(714,692),(713,680)],5)),
 ('khoonta-bays','rm-f-paper','floor-L1',[(780,1217),(816,1217),(816,1225),(780,1225)]),('khoonta-bays','rm-f-floor_field','context',[(780,1217),(780,1225),(761,1226),(761,1218)]),
 ('khoonta-bays','rm-f-paper','floor-L1',[(882,1217),(914,1217),(914,1225),(882,1225)]),
 ('mighoya-beach','rm-f-paper','floor-L1',[(1378,780),(1387,780),(1387,816),(1378,816)]),('mighoya-beach','rm-f-floor_field','context',[(1378,780),(1387,780),(1387,759),(1378,759)])]
