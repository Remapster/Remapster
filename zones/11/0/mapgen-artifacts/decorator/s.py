import subprocess,glob
from PIL import Image,ImageDraw
B={'NE':(1110,1030,1134,1056),'W':(790,1158,814,1184),'SWa':(766,1622,790,1646),'SWb':(790,1644,814,1668),'hub5':(1044,1392,1068,1416),'A':(1182,1314,1206,1338),'B':(1190,1326,1214,1350),'C':(1184,1356,1208,1380),'D':(1190,1382,1214,1406),'J':(1156,1300,1180,1324),'h1':(1402,1284,1426,1308),'h2':(1396,1316,1420,1340),'h3':(1404,1330,1428,1354),'h4':(1414,1318,1438,1342),'hubW':(976,1310,1000,1334),'hubNE':(1036,1298,1060,1322),'G':(1168,1340,1192,1364),'I':(1228,1360,1252,1384),'K':(1208,1284,1232,1308),'hubSW':(990,1366,1014,1390)}
s=Image.new('RGB',(1610,1720)); d=ImageDraw.Draw(s)
for i,(n,b) in enumerate(B.items()):
    o=subprocess.run(['./xi','crop','11','0','%d,%d'%b[:2],'%d,%d'%b[2:],'--zoom','13','--maps','texture:tunnels','--gamma','1.8'],capture_output=True,text=True).stdout
    p=[w for w in o.split() if w.endswith('.png')][0]
    x,y=i%5*322,i//5*430
    s.paste(Image.open(p).convert('RGB'),(x,y+14)); d.text((x,y),n+str(b))
s.save('scratch/slopes.png')
