import re,sys
m=open('preview/map.svg').read()
for i,x,y in (('wall-3',921,1052),('wall-4',921,1060),('wall-5',936,1052),('wall-t9c383',936,1061)):
    d=re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%i,m)[1]
    p=[(float(a)*4,float(b)*4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
    n=[q for q in p if abs(q[0]-x)<2.5 and abs(q[1]-y)<2.5]
    print(i,'end height',round(max(q[1] for q in n)-min(q[1] for q in n),2) if n else None,end='; ')
print()
