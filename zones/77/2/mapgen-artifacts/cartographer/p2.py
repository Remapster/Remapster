import json
exec(open('scratch/pt.py').read().split("print({k")[0])
def ins(x,y,S): return any(inr(x,y,p[0]) and not any(inr(x,y,h) for h in p[1:]) for _,p in S)
for y in range(628,772,8): print(y,[next((x for x in range(500,700) if ins(x+.3,y+.3,W)),None)])
for y in range(494,532,2): print(''.join('1' if ins(x+.3,y+.3,R) else '0' for x in range(1030,1076)))
B=json.load(open('barriers.geojson'))
# doorways: every neighbour pair in the grid
C=[(1052,512),(924,512),(924,640),(1052,640),(1180,640),(1308,640),(924,768),(1052,768),(1180,768),(1308,768),(1436,768),(924,896),(1052,896),(1180,896),(1308,896),(1436,896),(1052,1024),(1436,1024),(924,1152),(1052,1152),(1180,1152),(1308,1152),(1436,1152),(924,1280),(1052,1280),(1180,1280),(1308,1280),(1436,1280),(924,1408),(1052,1408),(1180,1408),(1308,1408),(924,1536),(1052,1536)]
for c in C:
  for d in((128,0),(0,128)):
    n=(c[0]+d[0],c[1]+d[1])
    if n in C:
      L=[ins(c[0]+d[0]/128*t+.3,c[1]+d[1]/128*t+.3,W) for t in range(50,79)]
      print(c,n,'open' if sum(L)>26 else 'closed '+''.join('01'[v] for v in L))
