src=open('scratch/build.py').read().split("open('out/decor.svg','w')")[0]
exec(src)
for x,y in[(1152,790),(1200,790),(1120,775),(970,900),(1000,890)]:
    P=shape('tree',.9)+(x,y); print(x,y,look(dist,P).min(),look(rdist,P).min(),look(fd,P).mean(),min(math.hypot((x-a)/42,(y-b)/50) for a,b in done))
bad=~floor
