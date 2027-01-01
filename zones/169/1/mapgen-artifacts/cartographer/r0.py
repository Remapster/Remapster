import re
p='out/drawing.svg';t=open(p).read()
for i in ['floor-19','floor-26','wall-9','wall-10','wall-tf2982','wall-11','wall-12','wall-13','wall-14']:
    t,n=re.subn(r'<path id="%s" [^>]*/>\n'%i,'',t);assert n==1,i
def d(i,new,layer):
    global t
    t,n=re.subn(r'<path id="%s" [^>]*/>'%i,'<path id="%s" class="rm-f-floor_built" data-layer="%s" data-covered="no" d="%s"/>'%(i,layer,new),t);assert n==1
d('floor-18','M730,648 L742,648 L742,712 L730,712Z','context')
d('floor-25','M748,666 L779,666 L779,678 L748,678Z','context')
open(p,'w').write(t)
