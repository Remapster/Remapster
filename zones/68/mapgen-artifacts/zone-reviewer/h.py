import json,math
from PIL import Image
T={1:'cave',2:'cave',3:'tunnels',4:'cave',5:'caves',6:'tunnel',7:'tunnels'}
def prof(m,a,b,n=26):
  d=json.load(open(f'maps/{m}/heightmap.{T[m]}.json'))['height'];im=Image.open(f'maps/{m}/heightmap.{T[m]}.webp')
  out=[]
  for i in range(n+1):
    x=a[0]+(b[0]-a[0])*i/n;y=a[1]+(b[1]-a[1])*i/n
    p=im.getpixel((int(x*2),int(y*2)));out.append(round(d['min']+p[0]/255*(d['max']-d['min']),1))
  print(m,a,b,out)
im=Image.open('maps/4/heightmap.cave.webp');print(im.getpixel((2100,2100)),im.getpixel((2020,2020)))
prof(4,(1028,1055),(1062,1062));prof(4,(1055,1025),(1062,1058));prof(4,(1090,1045),(1060,1062))
prof(1,(1012,1100),(990,1125));prof(1,(985,1085),(988,1122))
prof(2,(1225,1110),(1258,1118));prof(2,(1376,905),(1374,935));prof(2,(1400,930),(1372,932))
prof(3,(945,1240),(925,1250));prof(3,(945,1320),(925,1310))
prof(5,(832,1032),(832,1062));prof(5,(858,1055),(830,1062))
prof(7,(1340,840),(1308,828));prof(7,(1352,842),(1388,838))
prof(1,(738,1064),(735,1040));prof(2,(676,1058),(660,1058));prof(3,(1048,1308),(1070,1308));prof(6,(988,888),(1006,888))
print('--- slope: steepest rise over 0.94 yalm (3 samples), and total')
def slope(m,a,b,name):
  d=json.load(open(f'maps/{m}/heightmap.{T[m]}.json'))['height'];im=Image.open(f'maps/{m}/heightmap.{T[m]}.webp')
  L=math.dist(a,b);n=int(L*2);h=[]
  for i in range(n+1):
    p=im.getpixel((int((a[0]+(b[0]-a[0])*i/n)*2),int((a[1]+(b[1]-a[1])*i/n)*2)));h.append(d['min']+p[0]/255*(d['max']-d['min']))
  s=max(abs(h[i+3]-h[i]) for i in range(n-2));print(m,name,'steepest %.1f per 0.94 yalm = %.0f deg'%(s,math.degrees(math.atan(s/.9375))),'range %.1f'%(max(h)-min(h)))
slope(4,(1028,1055),(1050,1059),'mound');slope(4,(1055,1025),(1058,1042),'mound')
slope(1,(1012,1100),(1000,1114),'mound');slope(2,(1225,1110),(1245,1115),'mound S');slope(2,(1376,905),(1375,920),'mound N')
slope(3,(945,1240),(925,1250),'mound N');slope(3,(945,1320),(925,1310),'mound S')
slope(5,(832,1032),(832,1050),'mound');slope(7,(1340,840),(1320,832),'mound W');slope(7,(1352,842),(1370,840),'mound E')
slope(2,(1118,935),(1128,925),'ledge oneway');slope(2,(990,1125),(1000,1115),'ledge');slope(3,(925,672),(935,664),'ledge');slope(3,(1052,1120),(1062,1112),'ledge');slope(6,(990,968),(1000,958),'ledge');slope(2,(1425,985),(1440,990),'ledge round')
slope(3,(1108,1178),(1118,1178),'ledge-3');slope(3,(1295,1060),(1308,1062),'ledge-4')
print('=== joints')
slope(1,(908,1048),(922,1062),'NW joint');slope(1,(1105,985),(1120,995),'N joint');slope(1,(1168,1050),(1182,1058),'E joint');slope(7,(1455,752),(1441,768),'joint');slope(3,(1053,732),(1050,752),'joint')
