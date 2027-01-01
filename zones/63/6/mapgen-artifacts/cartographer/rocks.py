p='out/drawing.svg'; s=open(p).read()
R={36:(43,"M848,1203 L850,1200 L853,1200 L855,1202 L855,1205 L853,1207 L850,1206 Z"),
37:(44,"M905,1237 L906,1234 L909,1232 L912,1234 L912,1237 L910,1239 L907,1239 Z"),
38:(45,"M1289,1172 L1291,1169 L1293,1168 L1296,1169 L1296,1173 L1294,1175 L1291,1175 Z")}
out=[]
for l in s.split('\n'):
    out.append(l)
    for k,(n,d) in R.items():
        if f'id="wall-{k}"' in l: out.append(f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d="{d}"/>')
open(p,'w').write('\n'.join(out))
