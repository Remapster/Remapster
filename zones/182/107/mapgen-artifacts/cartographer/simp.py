import json,math
d=json.load(open('walkable.geojson'))
def dp(p,t):
    if len(p)<3:return p
    a,b=p[0],p[-1];L=math.hypot(b[0]-a[0],b[1]-a[1])
    m,i=0,0
    for k in range(1,len(p)-1):
        q=p[k]
        s=abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L if L else math.hypot(q[0]-a[0],q[1]-a[1])
        if s>m:m,i=s,k
    return [a,b] if m<t else dp(p[:i+1],t)[:-1]+dp(p[i:],t)
r=d['features'][0]['geometry']['coordinates'][0]
print([(round(a),round(b)) for a,b in dp(r,1.3)])
