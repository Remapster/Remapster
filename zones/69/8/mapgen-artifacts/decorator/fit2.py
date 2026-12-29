import sys; sys.path.insert(0,'scratch')
import fit
for led,box,dirs,lim in [('ledge-t6baec',(1186,1244,1030,1062),range(10,176,8),0),('ledge-t9f32e',(1030,1062,984,1012),range(-80,-20,6),0),('ledge-1',(998,1024,796,806),range(168,196,4),0),('ledge-2',(1318,1338,922,934),range(168,196,4),0)]:
    a=fit.segs
    fit.segs=[g for g in a if any(box[0]-60<p[0]<box[1]+60 and box[2]-60<p[1]<box[3]+60 for p in g[1:])]
    for s in (.65,1):
        r=[]
        for x in range(box[0],box[1],2):
            for y in range(box[2],box[3],2):
                for d in dirs:
                    q=fit.score(x,y,d,s,led)
                    if q: r.append((round(min(q),1),round(q[0],1),round(q[1],1),x,y,d))
        print(led,s,len(r),sorted(r,reverse=True)[:6],flush=True)
    fit.segs=a
