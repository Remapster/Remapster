from PIL import Image
P={'court24 G-5':(915,698),'court24 F-6':(778,798),'court24 J-9':(1286,1170),'court24 K-8':(1330,1000),'court24 I-5':(1133,698),'court24 J-6':(1270,798),'court24 F-9':(762,1170),'court24 F-8':(718,1000),
'mid NW':(805,690),'mid NW2':(815,740),'mid NE':(1243,690),'mid NE2':(1238,735),'mid E':(1382,1105),'mid E2':(1335,1110),'mid W':(666,1105),'mid W2':(713,1110),'terrace':(752,775),'terrace E':(1296,775),'land':(600,500)}
for k,(x,y) in P.items():
  print(k,*['#%02x%02x%02x'%Image.open(f'scratch/whole2/{m}-64-64-1984-1984-x1.png').convert('RGB').getpixel((x-64,y-64)) for m in('map','original')])
