import re
p='out/drawing.svg'; s=open(p).read()
def d(i,new):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%i,lambda m:m.group(1)+new,s); assert n==1,i
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
hull=re.search(r'id="floor-1".*? d="([^"]*)"',s).group(1)
a=hull.index('L1208,1588'); b=hull.index('L857,1630'); c=hull.index('Z')
holes=hull[c+1:].strip().split('Z')
d('floor-1',hull[:a]+'L1076,1563 L1076,1447 L974,1447 L974,1560 L981,1560 L981,1630 '+hull[b:c+1]+' '+holes[0].strip()+' Z')
d('floor-3','M981,1560 L1069,1560 L1069,1630 L981,1630 Z')
rm('floor-4'); rm('wall-1')
d('wall-tffbd6','M919,1508 L919,1560 L981,1560')
d('wall-tc369d','M974,1560 L974,1447 L1076,1447 L1076,1563 L1069,1563 L1069,1630')
d('wall-t87139','M857,1630 L1069,1630')
s=s.replace('<path id="wall-tc369d"','<path id="wall-t34161" data-layer="walls" class="rm-s-wall_built" d="M1076,1563 L1214,1563"/>\n<path id="wall-tc369d"')
s=s.replace('<path id="wall-2"','<path id="floor-5" data-layer="floor-L0" class="rm-f-floor_built" d="M857,1630 L974,1630 L974,1706 L948,1706 L892,1677 Z M1076,1630 L1193,1630 L1158,1677 L1102,1706 L1076,1706 Z"/>\n<path id="wall-t55997" data-layer="walls" class="rm-s-wall_built" data-unreached="1" d="M1069,1630 L1193,1630"/>\n<path id="wall-2"')
open(p,'w').write(s)
