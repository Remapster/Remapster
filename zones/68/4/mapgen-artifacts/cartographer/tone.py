import re
s=open('preview/map.svg').read(); t=s[s.index('<g id="shading.gen.tone"'):s.index('<g id="shading.gen.drops"')]
for m in re.finditer(r'<path[^>]*?id="([^"]*)"([^>]*?) d="([^"]*)"([^>]*)>',t):
    for sub in m[3].split('M')[1:]:
        n=[float(v)*4 for v in re.findall(r'-?\d+\.\d+|-?\d+',sub)]
        print(m[1],m[2],m[4],'x',min(n[::2]),max(n[::2]),'y',min(n[1::2]),max(n[1::2]))
print(s[41503:41700]); print(re.findall(r'<style.*?</style>',s,re.S)[0][:300]); print(t[-200:])
