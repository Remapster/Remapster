p='out/drawing.svg'; s=open(p).read()
def L(i,d): return f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n'
west=(L('ledge-2','M815,1059 L817,1054 L821,1051 L826,1049 L832,1050 L837,1055 L838,1059 L835,1063 L835,1067 L834,1069')
 +L('ledge-3','M827,921 L832,923 L838,922')
 +L('ledge-4','M901,1051 L901,1062'))
east=(L('ledge-5','M1146,1125 L1152,1125 L1159,1126')
 +L('ledge-6','M1082,1050 L1083,1056 L1084,1062'))
assert 'ledge-2' not in s
for a,new in (('<path id="wall-1" ',west),('<path id="wall-7" ',east)):
    assert s.count(a)==1; s=s.replace(a,new+a)
open(p,'w').write(s)
