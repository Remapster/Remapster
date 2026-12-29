import re
s=open('scratch/tone.py').read().split("for k,v")[0].split("pts=")[0]
exec(s)
for k,(x,y) in {'lower court 24 yalm (915,700)':(915,698),'(775,800) 24':(778,798),'(1290,1165) 24':(1286,1170),'middle court 2 yalm (1385,1115)':(1382,1105),'terrace 40 (760,770)':(752,775),'terrace 40 (1390,1000)':(1392,1005)}.items():
  print(k,{m:i.getpixel((x-64,y-64)) for m,i in ims.items()})
