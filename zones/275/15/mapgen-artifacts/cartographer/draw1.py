p='out/drawing.svg'; s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n</svg>\n'
def P(t): 
    n=t.split(); return 'M'+' L'.join(n[:1]+n[1:]) if n[-1]!='Z' else 'M'+' L'.join(n[:-1])+' Z'
def wall(i,t): return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{P(t)}"/>'
def floor(i,t,l='floor-L0'): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"'+(' fill-rule="evenodd"' if isinstance(t,list) else '')+f' d="{" ".join(P(x) for x in (t if isinstance(t,list) else [t]))}"/>'
rev=lambda t:' '.join(reversed(t.split()))
wh='769,1075 687,1075 687,1001 585,1001 585,1103 687,1103 687,1093 769,1093'
wa='769,1075 787,1057 787,983 769,965 769,947 787,929 805,929 823,947 897,947 915,929 918,929 918,926 915,926'
wb='933,926 930,926 930,929 933,929 951,947 951,965 933,983 933,1057 951,1075'
wc='951,1093 933,1111 915,1111 897,1093 823,1093 805,1111 787,1111 769,1093'
wi='805,983 823,965 897,965 915,983 915,1057 897,1075 823,1075 805,1057 Z'
ma='951,1075 979,1075 979,1011 1033,1011 1033,1001 1071,1001 1092,1014 1140,1014 1161,1001 1199,1001 1199,1075 1253,1075 1253,1139 1281,1139'
mb='1281,1157 1235,1157 1235,1093 1199,1093 1199,1103 1161,1103 1140,1090 1092,1090 1071,1103 1033,1103 1033,1029 997,1029 997,1093 951,1093'
ea='1281,1139 1299,1121 1299,1047 1281,1029 1281,1011 1299,993 1317,993 1335,1011 1409,1011 1427,993 1427,965 1363,965 1363,916 1366,916'
eb='1378,916 1381,916 1381,947 1445,947 1445,993 1463,1011 1463,1029 1445,1047 1445,1121 1463,1139 1463,1157 1445,1175 1427,1175 1409,1157 1335,1157 1317,1175 1299,1175 1281,1157'
ei=' '.join(f'{int(a.split(",")[0])+512},{int(a.split(",")[1])+64}' if a!='Z' else a for a in wi.split())
g=[('west-hall','West Hall',[floor('floor-1',wh+' Z'),wall('wall-tc634d',wh)]),
('west-ring','West Ring',[floor('floor-2',[' '.join([wa,wb,wc,'Z']),wi]),floor('floor-5','915,926 915,892 933,892 933,926 Z','context'),wall('wall-tbcfc7',wa),wall('wall-t458d2',wb),wall('wall-ta40ce',wc),wall('wall-t3ef2b',wi)]),
('middle-hall','Middle Hall',[floor('floor-3',' '.join([ma,mb,'Z'])),wall('wall-tf0115',ma),wall('wall-t6f0fa',mb)]),
('east-ring','East Ring',[floor('floor-4',[' '.join([ea,eb,'Z']),ei]),floor('floor-6','1366,916 1366,882 1378,882 1378,916 Z','context'),wall('wall-t87744',ea),wall('wall-ta322f',eb),wall('wall-tc81c0',ei)])]
b='\n'.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>' for i,n,e in g)
b=b.replace('id="floor-5"','id="floor-5" data-covered="no"')
open(p,'w').write(s.replace('</svg>',b+'\n</svg>'))
