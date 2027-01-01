import re
T=[(759,1024),(771,961),(902,1091),(1013,1154),(1089,1143),(1223,1018),(1201,1061)]
for f in("drawing.svg","map.svg"):
    s=open(f).read()
    print(f,len(s),"ring ids:",re.findall(r'wall-10[1-7]\b',s))
    for m in re.finditer(r'<path\b[^>]*>',s):
        e=m.group(0); d=re.search(r'\bd="([^"]*)"',e); i=re.search(r'\bid="([^"]*)"',e)
        if not d: continue
        for sub in re.split(r'(?=[Mm])',d.group(1)):
            n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
            if len(n)<6: continue
            xs,ys=n[::2],n[1::2]
            if max(xs)-min(xs)<20 and max(ys)-min(ys)<20:
                cx,cy=(max(xs)+min(xs))/2,(max(ys)+min(ys))/2
                for t in T:
                    if abs(cx-t[0])<8 and abs(cy-t[1])<8: print("  small shape",i and i.group(1),t,e[:120])
    if f=="drawing.svg":
        e=re.search(r'<path id="floor-1"[^>]*>',s).group(0); d=re.search(r'\bd="([^"]*)"',e).group(1)
        subs=[x for x in d.split('Z') if x.strip()]
        for x in subs:
            n=[float(v) for v in re.findall(r'-?\d+\.?\d*',x)]; print("  floor-1 part",min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2]))
