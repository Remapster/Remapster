p='out/decor.svg'; s=open(p).read()
a='<path id="abbey.bridge.stairs" data-layer="stairs" class="rm-s-stair" d="M1081,1027 L1078,1031 M1084,1029 L1081,1034 M1087,1031 L1084,1036"/>'
assert a in s
s=s.replace(a,'\n'.join(f'<path id="abbey.stair-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>' for i,d in enumerate(['M1081,1027 L1078,1031','M1084,1029 L1081,1034','M1087,1031 L1084,1036'],1)))
open(p,'w').write(s)
