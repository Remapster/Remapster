import subprocess,re
L={"cave bank mid":(1246,1180,1256,1190),"cave bank SW":(1239,1184,1243,1195),"cave bank NE":(1250,1172,1262,1180),"hall bank N (nw)":(896,794,896,806),"hall bank E (nw)":(936,834,922,834),"ramp nw":(866,848,884,872),"ramp sw":(852,1056,868,1036),"north cave bank":(976,738,990,740),"north cave open":(976,725,992,726),"tunnel to -18":(1248,1128,1248,1156)}
for n,(a,b,c,d) in L.items():
    o=subprocess.run(["./mgpy","measure.py","line",*map(str,(a,b,c,d)),"--climb","0.2"],capture_output=True,text=True).stdout
    print("==",n);print(o)
