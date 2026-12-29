p='out/drawing.svg'
s=open(p).read()
W=lambda i,d:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
F=lambda i,d:f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>'
g=lambda i,n,*c:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(c)+'\n</g>\n'
b=g('hall','Hall and corridors',
F('floor-1','M963,867 L1085,867 L1085,916 L1117,916 L1117,940 L1085,940 L1085,980 L1120,980 L1120,1004 L1085,1004 L1085,1053 L1036,1053 L1036,1088 L1012,1088 L1012,1053 L963,1053 L963,1004 L931,1004 L931,980 L963,980 L963,940 L928,940 L928,916 L963,916 Z'),
W('wall-tcb79a','M928,916 L963,916 L963,867 L1085,867 L1085,916 L1117,916 L1117,940 L1085,940 L1085,980 L1120,980'),
W('wall-td9c95','M1120,1004 L1085,1004 L1085,1053 L1036,1053 L1036,1088'),
W('wall-t48cdf','M1012,1088 L1012,1053 L963,1053 L963,1004 L931,1004 L931,980 L963,980 L963,940 L928,940'))
b+=g('west-chamber','West chamber',F('floor-2','M867,899 L928,899 L928,957 L867,957 Z'),
W('wall-t54d32','M928,923 L928,899 L867,899 L867,957 L928,957 L928,933'))
b+=g('east-chamber','East chamber',F('floor-3','M1120,963 L1181,963 L1181,1021 L1120,1021 Z'),
W('wall-t9f84a','M1120,987 L1120,963 L1181,963 L1181,1021 L1120,1021 L1120,997'))
b+=g('south-chamber','South chamber',F('floor-4','M995,1088 L1053,1088 L1053,1149 L995,1149 Z'),
W('wall-t0e125','M1019,1088 L995,1088 L995,1149 L1053,1149 L1053,1088 L1029,1088'))
open(p,'w').write(s[:s.index('</defs>')+7]+'\n'+b+'</svg>\n')
