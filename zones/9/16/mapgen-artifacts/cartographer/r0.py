import re
p='out/drawing.svg'; s=open(p).read()
tok=dict(re.findall(r'^\.(rm-[\w-]+)(\{.*\})$',open('style/tokens.css').read(),re.M))
s=re.sub(r'^\.(rm-[\w-]+)\{.*\}$',lambda m:'.'+m[1]+tok[m[1]],s,flags=re.M)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
for i in 'floor-2 wall-tb3d5a wall-1 wall-2 wall-3 ledge-t8e712 ledge-tb7847 ledge-1'.split(): drop(i)
B='class="rm-s-wall_built" data-layer="walls"'
# the ring and the lift's platform are one disc; no hole in it
s=s.replace(' M1010,1024 A14 14 0 1 0 1038,1024 A14 14 0 1 0 1010,1024 Z"/>','"/>')
new=f'''<path id="wall-tb3d5a" {B} data-pit="1" d="M1009,968 A15 15 0 0 1 995,991 A43 43 0 0 0 982,1016 L1005,1016 A21 21 0 1 1 1005,1032 L967,1032 A58 58 0 1 0 1065,983 A15 15 0 0 1 1039,968 A58 58 0 0 0 1009,968 Z"/>
<path id="wall-t00a5f" {B} d="M983,983 A58 58 0 0 0 967,1032"/>
<path id="ledge-tb7847" {B} d="M1013,1016 A14 14 0 1 1 1013,1032"/>
'''
i=s.index('</g>'); s=s[:i]+new+s[i:]
open(p,'w').write(s)
