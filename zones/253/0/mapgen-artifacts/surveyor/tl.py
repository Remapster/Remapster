import re,sys
s=open(sys.argv[1]).read()
boxes={'ridge':(165,250,235,312),'NW-N':(222,174,248,192),'N-NE':(322,155,356,194),'NE-SE':(360,264,378,290),'SW-SE':(250,335,287,352)}
t={k:0 for k in boxes}
for d in re.findall(r' d="([^"]+)"',s):
    p=[(float(a)/4,float(b)/4) for a,b in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',d)]
    for a,b in zip(p,p[1:]):
        for k,(u0,v0,u1,v1) in boxes.items():
            if u0<a[0]<u1 and v0<a[1]<v1:t[k]+=((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
print({k:round(v) for k,v in t.items()})
