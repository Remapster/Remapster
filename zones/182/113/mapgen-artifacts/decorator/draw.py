import json,re
S=json.load(open('style/stencils.json'))
def use(i,sid,x,y,k=1):
    w,h=S[sid]['size_px'];ax,ay=S[sid]['anchor_px'];f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    return f'<use id="{i}" data-layer="decorations" href="#rm-{sid}" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w*k)}" height="{f(h*k)}"/>'
def stairs(i,ls):
    return f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="'+' '.join(f'M{a},{y} H{b}' for y,a,b in ls)+'"/>'
g={'low-terrace':[
 stairs('stairs-low-south',[(1345,605,627),(1350,605,627),(1355,611,627),(1360,619,627)]),
 use('tree-low-1','tree',716,1182), use('tree-low-2','tree',754,1150,.95),
 use('tree-low-3','tree',750,1272,.95), use('tree-low-4','tree',854,1224), use('tree-low-5','tree',824,1256,.92),
 use('shrub-low-1','bush-3',762,1190)],
'middle-terrace':[
 '<path id="water.fountain" data-layer="water" class="rm-f-pond" d="M975,1042 L1025,1042 L1038,1055 L1038,1105 L1025,1118 L975,1118 L962,1105 L962,1055 Z"/>',
 '<path id="fountain-rim" data-layer="landmarks" class="rm-f-paper rm-s-building" fill-rule="evenodd" d="M971,1030 L981,1034 L1019,1034 L1029,1030 L1050,1051 L1046,1061 L1046,1099 L1050,1109 L1029,1130 L1019,1126 L981,1126 L971,1130 L950,1109 L954,1099 L954,1061 L950,1051 Z M975,1042 L962,1055 L962,1105 L975,1118 L1025,1118 L1038,1105 L1038,1055 L1025,1042 Z"/>',
 '<path id="fountain-figure" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M994,1062 L1006,1062 L1006,1068 L1012,1072 L1012,1088 L1006,1092 L1006,1098 L994,1098 L994,1092 L988,1088 L988,1072 L994,1068 Z"/>',
 stairs('stairs-middle-north',[(y,861,883) for y in range(945,909,-5)]+[(905,866,883),(900,873,883)]),
 stairs('stairs-middle-south',[(y,1117,1139) for y in range(1216,1252,5)]+[(1256,1117,1132),(1261,1117,1126)])],
'high-terrace':[
 stairs('stairs-high-north',[(815,1117,1139),(810,1117,1139),(805,1126,1139),(800,1130,1139)]),
 use('tree-high-1','tree',1282,1006,1.08), use('tree-high-2','tree',1255,1033,.92), use('tree-high-3','tree',1362,986,1.08),
 use('shrub-high-1','bush-3',1350,1012)]}
t=re.sub(r'(<g id="[^"]*" data-name="[^"]*">\n).*?(</g>)',r'\1\2',open('decor.svg').read(),flags=re.S)
for k,v in g.items():
    t,n=re.subn(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',t);assert n==1
open('out/decor.svg','w').write(t)
