import re
p='out/decor.svg'; s=open(p,encoding='utf-8',newline='').read()
for i,foot in {14:1279,15:1317,19:1419,28:487,29:526}.items():
    m=re.search(rf'<use id="tree-{i}" .*?/>',s); o=m[0]
    w=float(re.search(r' width="([\d.]+)"',o)[1])
    n=re.sub(r' x="[\d.]+"',f' x="{foot-19.3*w/36:.1f}"',o)
    n=re.sub(r'translate\(\d+ 0\)',f'translate({2*foot} 0)',n)
    s=s.replace(o,n)
open(p,'w',encoding='utf-8',newline='').write(s)
