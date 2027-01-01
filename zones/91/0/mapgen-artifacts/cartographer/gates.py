import subprocess,math,sys
G={'_2j0':(1284,686,27),'_2j1':(1271,707,27),'_2j2':(1160,618,131),'_2j3':(1388,687,60),'_2j4':(1087,1742,25),'_2j5':(1085,788,60),'_2j6':(1121,864,90),'_2j7':(1302,826,158),'_2j8':(1488,1120,0),'_2j9':(816,1681,10),'_2ja':(495,1455,260)}
for k,(x,y,a) in G.items():
  for s,yaw in (('a',a),('b',(a+180)%360)):
    d=8 if k in('_2j0','_2j1') else 11
    cx=round(x-d*math.sin(math.radians(yaw)));cy=round(y+d*math.cos(math.radians(yaw)))
    r=subprocess.run(['./mg','view','91/0','--at',f'{cx},{cy}','--yaw',str(yaw),'--fov','65','--size','640x480','--out',f'views/g{k}{s}.png'],capture_output=True,text=True)
    print(k,s,cx,cy,yaw,r.returncode,(r.stdout+r.stderr)[-150:].strip())
