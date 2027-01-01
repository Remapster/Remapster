import re
P='out/decor.svg'; s=open(P).read()
S={'tree':(22,50,44,52),'bush':(16,23,32,25)}
for i,x,y,f in [('tree-1',607,790,.92),('bush-1',630,745,.92),('tree-2',642,813,1),('bush-3',815,776,.92),('tree-6',622,1258,1),('bush-6',640,1283,.92)]:
    a,b,w,h=[v*f for v in S[i.split('-')[0]]]
    s,n=re.subn(rf'(<use id="{i}" [^>]*?) x="[^"]*" y="[^"]*" width="[^"]*" height="[^"]*"/>',lambda m:f'{m[1]} x="{x-a:g}" y="{y-b:g}" width="{w:g}" height="{h:g}"/>',s); assert n==1,i
open(P,'w').write(s)
