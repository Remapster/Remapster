import sys
g=int(sys.argv[1])
s=open('scratch/build_L0.py').read()
a="1123,1067 1141,1067 1141,1484"
assert a in s
top=1086
s=s.replace(a,f"1123,1067 1141,1067 1141,{top-g} 1074,{top-g}')\nF('aqueduct-west','1074,{1206+g} 1141,{1206+g} 1141,1484")
s=s.replace("W('aqueduct-west','1074,1078 1074,623","F('aqueduct-west','1074,%d 1141,%d 1141,1206 1074,1206','floor-L1')\nW('aqueduct-west','1074,1078 1074,623"%(top,top),1)
open('scratch/build.py','w').write(s)
