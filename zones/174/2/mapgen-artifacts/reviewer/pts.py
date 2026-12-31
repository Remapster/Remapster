import json,re
from xml.etree import ElementTree as ET
fb=json.load(open("cartographer.feedback.json"))["remarks"][0]["text"]
secs=re.findall(r'([A-Z]-\d+): ((?:\(\d+,\d+\)(?:, )?)+)',fb)
P={}
for e in ET.parse("drawing.svg").iter():
    i=e.get("id") or ""
    d=e.get("d")
    if d: P[i]=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',d)]
for c,s in secs:
    pts=[tuple(map(int,p)) for p in re.findall(r'\((\d+),(\d+)\)',s)]
    for i,q in P.items():
        n=[p for p in pts if min((abs(p[0]-a)+abs(p[1]-b)) for a,b in q)<=1.5] if q else []
        if n: print(c,i,len(n),"of",len(pts), [p for p in pts if p not in n])
for i,q in P.items():
    if re.fullmatch(r'wall-\d+',i): print(i,q)
