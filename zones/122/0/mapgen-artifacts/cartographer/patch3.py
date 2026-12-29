s=open('scratch/build.py').read()
def rep(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
rep("def hall(tr,a):\n","""# the outer hall's own outlines where they are no reflection of the north hall's
OWN={A28:'104,1163 100,1152 50,1140 29,1220 53,1225 63,1234 63,1257 84,1258 94,1245',
 A37:'256,1193 273,1186 308,1197 315,1211 304,1258 279,1254 267,1259 264,1278 243,1277 236,1263',
 A53:'272,1135 278,1156 321,1169 329,1165 349,1116 326,1105 318,1095 320,1088 327,1076 311,1067 308,1057'}
def hall(tr,a,own=None):
""")
rep("    T=lambda s:tr(P(s) if isinstance(s,str) else s)\n    ring=","    T=lambda s:own(P(OWN[s])) if own and isinstance(s,str) and s in OWN else tr(P(s) if isinstance(s,str) else s)\n    ring=")
rep("hall(lambda p:e(hallB(p)),b)","hall(lambda p:e(hallB(p)),b,own=e)")
open('scratch/build.py','w').write(s)
