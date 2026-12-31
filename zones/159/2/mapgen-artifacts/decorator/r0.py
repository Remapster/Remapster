import re
p='out/decor.svg'; s=open(p).read()
shore="L916,1056 L920,1051 L920,1049 L880,1049 C868,1049 858,1038 858,1024 C858,1010 868,999 880,999 L920,999 L920,997 L916,992 Z"
pond="M916,979 L916,973 L871,973 L843,1000 L837,1010 L837,1037 L843,1048 L871,1075 L916,1075 L916,1069 "+shore
edge="M920,999 L880,999 C868,999 858,1010 858,1024 C858,1038 868,1049 880,1049 L920,1049"
for i,d in(("pond-garden",pond),("pond-garden-edge",edge)):
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1
a='<g id="south" data-name="Southern corridors">\n'; assert a in s
if 'one-way-to-map-1' not in s:
    s=s.replace(a,a+'<use id="one-way-to-map-1" href="#rm-one-way" data-layer="decorations" x="1329.2" y="1393.3" width="78.4" height="28"/>\n')
open(p,'w').write(s)
