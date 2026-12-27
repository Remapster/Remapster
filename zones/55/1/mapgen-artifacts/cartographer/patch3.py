s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("1188,1123 1182,1146","1186,1123 1180,1141 1172,1144"); r("1195,1124 1203,1127 1197,1147","1195,1124 1204,1127 1199,1147 1206,1148")
r("[cat(c['ie_a'],c['ie_b'])]","[cat(c['ie_a'],c['ie_b']),ir['ie']]"); r("[cat(c['is_a'],c['is_b'])]","[cat(c['is_a'],c['is_b']),ir['is']]")
r("rf={k:v[0]","# rocks in the middle of the round islands\nir={'ie':P(\"997,855 1003,858 1003,863 998,868 992,868 989,863\"),'is':P(\"933,1175 938,1178 938,1184 934,1188 928,1188 925,1183 929,1177\")}\nrf={k:v[0]")
r("src=open('drawing.svg')","""wall('north-islands',ir['ie'],'wall-island-rock-n',z=True); wall('south-islands',ir['is'],'wall-island-rock-s',z=True)
wall('southeast-beach',P("1182,1168 1177,1169 1175,1174 1176,1179 1180,1182 1189,1183"),'ledge-ramp-s')
wall('east-beach',P("1197,1062 1192,1063 1186,1060 1182,1056 1180,1052 1179,1048"),'ledge-ramp-n')
wall('east-beach',P("1193,1046 1202,1047 1208,1053"),'ledge-ramp-n2')
src=open('drawing.svg')""")
# the input drawing.svg may now be the last drawing: always start from the empty r0 one
open('scratch/build.py','w').write(s)
