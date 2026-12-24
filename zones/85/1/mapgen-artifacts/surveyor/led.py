import re,sys
for p in re.findall(r'<path id="wall[^>]*? d="([^"]+)"',open(sys.argv[1]).read()):
    q=[(float(a)/4,float(b)/4) for a,b in re.findall(r'([-\d.]+),([-\d.]+)',p)]
    if any(309<a<316 and 262<b<267 for a,b in q):print(q)
