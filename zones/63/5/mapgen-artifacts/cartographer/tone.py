import re
s=open('preview/map.svg').read()
i=s.find('id="shading.gen.tone"'); j=s.find('id="shading.gen.drops"')
seg=s[i:j]
for t in re.findall(r'<(?:path|image|rect|g)[^>]*>',seg):
    d=re.search(r' d="([^"]*)"',t); print(re.sub(r' (d|href)="[^"]*"','',t)[:250])
    if d:
        for sub in d.group(1).split('M')[1:]:
            n=[float(x)*4 for x in re.findall(r'-?\d+\.?\d*',sub)]
            print('   ',len(n)//2,'x',round(min(n[::2])),round(max(n[::2])),'y',round(min(n[1::2])),round(max(n[1::2])))
