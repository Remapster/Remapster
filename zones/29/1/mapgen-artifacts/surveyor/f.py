exec(open('scratch/off.py').read().split("big=")[0])
# islands of the game map west of 140 at offset (24.5,200)
for n,(x,y) in {'W1':(124,250),'W2':(102,292),'W3':(111,327),'W4':(132,195),'hole1':(308,284),'hole2':(268,308),'hole3':(330,310)}.items():
    print(n,'south',sum(r[1][0]<=x+4 and r[1][2]>=x-4 and r[1][1]<=y+4 and r[1][3]>=y-4 for r in z.values()),'north',[ (k,r[0]) for k,r in z.items() if r[0][:2] in('md','nr') and r[1][0]+24<=x+4 and r[1][2]+24>=x-4 and r[1][1]+200<=y+4 and r[1][3]+200>=y-4][:3])
