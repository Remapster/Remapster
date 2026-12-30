p='out/report.md';s=open(p).read()
a="H-8, G-8, F-8, G-7 up the ramp, west along F-7, down the ramp beside ledge-t12214, then round the north end of the ledge at F-7 and round"
assert a in s
s=s.replace(a,"H-8, G-8, F-8, north on the low ground of F-7, round the north end of ledge-tdf342 where the slope is smooth, and round")
s=s.replace("- Upper field to the north tunnel","- Upper field to the blind tunnel at F-7: west along G-7 and F-7, then down the ramp beside ledge-t12214. Open, dashed round its end.\n- Upper field to the north tunnel")
open(p,'w').write(s)
