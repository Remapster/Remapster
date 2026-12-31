import re,json
s=open('out/decor.svg').read()
new='''<path id="water.lower-pool" data-layer="water" class="rm-f-pond" d="M968,1174 L973,1174 L975,1181 L981,1192 L990,1197 L1000,1198 L1007,1196 L1011,1194 L1008,1182 L1004,1178 L1002,1173 L988,1172 L981,1168 Z"/>
<path id="water.gully" data-layer="water" class="rm-f-pond" d="M1002,1173 L1004,1178 L1008,1182 L1011,1194 L1017,1193 L1022,1196 L1038,1211 L1040,1212 L1043,1207 L1043,1200 L1040,1192 L1025,1175 L1015,1168 L1007,1168 Z"/>'''
s,n=re.subn(r'<path id="water.lower-pool"[^>]*/>',new,s); assert n==1
open('out/decor.svg','w').write(s)
pts=lambda t:set(re.findall(r'-?\d+,-?\d+',t))
D=set().union(*(pts(m) for m in re.findall(r' d="([^"]+)"',open('drawing.svg').read())))
for i,d in re.findall(r'<path id="(water[^"]+)"[^>]* d="([^"]+)"',s): print(i,'points not in drawing:',pts(d)-D)
for f in json.load(open('stops.geojson'))['features']:
    if f['properties']['kind']=='drop': print(f['id'],f['geometry']['coordinates'][:2],f['properties'])
