import re
def ids(p):
    s=open(p).read(); d={}
    for m in re.finditer(r'<(path|rect|use|circle|ellipse|polygon|polyline|line|text)\b[^>]*?\bid="([^"]+)"[^>]*>',s): d[m[2]]=m[0]
    return d
a,b=ids('original.svg'),ids('map.svg')
for k in sorted(set(a)|set(b)):
    if a.get(k)!=b.get(k): print(k, 'ORIG' , a.get(k,'-')[:200], '\n     MAP', b.get(k,'-')[:200])
