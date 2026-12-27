s=open('scratch/build.py').read()
if 'NUDGE' not in s:
    s=s.replace("T=1.8\n","""T=1.8
NUDGE={(927,549):(925,551),(920,544):(918,546),(934,545):(936,543),(1058,1308):(1060,1306),(1064,1312):(1066,1310),(1049,1310):(1047,1311),(1241,1374):(1239,1376),(1250,1372):(1252,1370),(1256,1376):(1258,1374)}
used=set()
def nud(p):
    used.update(set(p)&set(NUDGE)); return [NUDGE.get(a,a) for a in p]
""")
    s=s.replace("w=wall(main,s,False); r=s","s=nud(s); w=wall(main,s,False); r=s")
    s=s.replace("r=ring(P[main],T);","r=nud(ring(P[main],T));").replace("hr=ring(P[h],T);","hr=nud(ring(P[h],T));")
    s=s.replace("[(646,893),(646,906),(705,906),(705,893)],[(646,960),(646,931),(688,931)]","[(646,906),(705,906)],[(646,893),(646,906)],[(705,893),(705,906)],[(646,960),(646,931)],[(646,931),(688,931)]")
    s+="\nprint('nudges unused',set(NUDGE)-used)\n"
open('scratch/build.py','w').write(s)
