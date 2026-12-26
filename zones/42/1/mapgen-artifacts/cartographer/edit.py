import re
p='out/drawing.svg';t=open(p).read()
for g in('northeast-shop','south-shop'):
    t,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',t,flags=re.S);assert n==1
def add(g,s):
    global t
    i=t.index('<g id="%s"'%g);j=t.index('</g>',i);t=t[:j]+s+'\n'+t[j:]
f='<path id="%s" data-layer="interiors" class="rm-s-room" data-sub-area="%s" d="%s"/>'
add('northeast-hall',f%('floor-19','back-room_northeast','M1398,886 L1398,883 L1422,883 L1422,896 L1398,896 L1398,894'))
add('southeast-hall',f%('floor-20','back-room_south','M1346,1217 L1344,1217 L1344,1242 L1357,1242 L1357,1217 L1354,1217'))
open(p,'w').write(t)
