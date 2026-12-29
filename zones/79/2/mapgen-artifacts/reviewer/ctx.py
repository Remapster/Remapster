import re,sys
s=open('map.svg').read()
print(re.findall(r'<(?:mask|linearGradient|radialGradient|filter|clipPath)[^>]*>',s)[:60])
for i in sys.argv[1:]:
    for m in re.finditer(r'<[^>]*"%s[-"][^>]*>'%re.escape(i),s):
        pre=s[:m.start()]
        gs=[];
        for t in re.finditer(r'<(/?)g\b([^>]*?)(/?)>',pre):
            if t[1]: gs.pop()
            elif not t[3]: gs.append(t[2][:160])
        print('##',i,re.sub(r' d="[^"]*"','',m[0])[:300],'\n   in',gs)
