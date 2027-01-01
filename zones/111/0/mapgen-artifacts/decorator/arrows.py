import math,re,json
s=open('drawing.svg').read(); L=[]
for t in re.findall(r"<path[^>]*>",s):
    if 'rm-s-' not in t: continue
    i=re.search(r'\bid="([^"]*)"',t)[1]; d=re.search(r'\bd="([^"]*)"',t)[1]
    for sub in re.split('(?=M)',d):
        n=list(map(float,re.findall(r'-?\d+\.?\d*',sub))); p=list(zip(n[::2],n[1::2]))
        if 'Z' in sub and p: p.append(p[0])
        for a,b in zip(p,p[1:]):
            k=max(1,int(math.dist(a,b)))
            L+=[(i,a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k) for j in range(k+1)]
def test(t,tip,gap):
    D=math.dist(t,tip); u=((tip[0]-t[0])/D,(tip[1]-t[1])/D); near={}; head=99; 
    for i,x,y in L:
        a=(x-t[0])*u[0]+(y-t[1])*u[1]; c=(x-t[0])*u[1]-(y-t[1])*u[0]
        if gap<a<D and abs(c)<6: near.setdefault(i,set()).add(int(a))
        if a>D-36: head=min(head,math.dist((x,y),(t[0]+u[0]*(a if a<D else D),t[1]+u[1]*(a if a<D else D)))-max(0,min(12,(D-a)*.4)))
    run=max([len(v) for v in near.values()]or[0])
    return round(head,1),run,{k:(min(v),max(v),len(v)) for k,v in near.items() if len(v)>15},round(math.degrees(math.atan2(u[1],u[0]))%360,1),round(D-gap-8)
def sweep(n,t,gap,xs,ys,top=6):
    r=[(test(t,(x,y),gap),x,y) for x in xs for y in ys]
    r=[q for q in r if q[0][0]>4]; r.sort(key=lambda q:(q[0][1],q[0][4])); print(n); [print(' ',q) for q in r[:top]]
if __name__=='__main__':
    sweep('mid',(1008,1072),25,range(800,990,6),(712,718))
    sweep('north',(1104,912),23,range(950,1052,6),(712,718))
    sweep('east',(1232,1040),20,range(1300,1390,5),(1356,1361))
    sweep('south',(1072,1296),25,range(1150,1216,4),(1358,1363,1367))
