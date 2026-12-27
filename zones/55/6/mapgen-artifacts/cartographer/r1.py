import re,json
t=open('out/drawing.svg').read()
def sub(i,a,b):
    global t
    m=re.search(rf'<path id="{i}"[^>]*>',t); s=m.group(0); assert s.count(a)==1,(i,a,s.count(a)); t=t.replace(s,s.replace(a,b))
rock='M924 1057 L928 1054 L932 1056 L935 1059 L936 1063 L934 1066 L929 1066 L925 1062 Z'
own=[m.group(1) for m in re.finditer(r'<path id="([^"]+)"[^>]*799 1115[^>]*>',t)]; print('knob in',own)
for i in own: sub(i,'799 1115','802 1114')
f=re.search(r'<path id="floor-1"[^>]* d="([^"]*)"',t).group(1); sub('floor-1',f,f+' '+rock)
sub('wall-40','M801 1111 L803 1120','M802 1114 L803 1120')
sub('floor-15','M782 1152 L810 1152 L814 1184 L772 1184 Z','M782 1152 L810 1152 L820 1160 L825 1174 L826 1184 L772 1184 Z')
assert 'id="wall-45"' not in t
a=re.search(r'<path id="wall-42"[^>]*/>',t).group(0)
t=t.replace(a,a+f'\n<path id="wall-45" data-layer="walls" class="rm-s-wall" d="{rock}"/>')
open('out/drawing.svg','w').write(t)
