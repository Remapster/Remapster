import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# today's classes
tok={m[1]:m[0] for m in re.finditer(r'\.(rm-[\w-]+)\{[^}]*\}',open('style/tokens.css').read())}
used=[k for k in tok if re.search(rf'class="{k}"',s)]
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+'\n'.join(tok[k] for k in used)+'\n'+m[2],s,flags=re.S)
sub('data-hole="1"','data-pit="1"',2)
# pools: old hole out of the floor; where the shore ends on the wall, the floor follows the shore
o10=' M858,1150 L863,1150 L866,1164 L861,1171 L856,1165 Z'
o12=' M879,1169 L887,1171 L895,1178 L910,1178 L914,1184 L914,1193 L907,1193 L897,1190 L886,1195 L881,1192 Z'
o14=' M931,1159 L935,1160 L937,1166 L933,1172 L931,1178 L926,1175 L926,1165 Z'
n10='M852,1155 L857,1149 L863,1150 L866,1164 L863,1171 L857,1174'
n12='M877,1187 L880,1180 L879,1169 L887,1171 L895,1178 L910,1178 L914,1183 L920,1188'
n14='M937,1177 L931,1178 L926,1175 L926,1165 L931,1158 L941,1156'
for o in(o10,o12,o14): sub(o,'',2) if s.count(o)==2 else sub(o,'')
for i,o,n in((10,o10,n10),(12,o12,n12),(14,o14,n14)): sub(f'd="{o[1:]}"',f'd="{n}"')
f=re.search(r'<path id="floor-1".*?/>',s)[0]; g=f
def r(a,b):
    global g
    assert g.count(a)==1,a; g=g.replace(a,b)
r('L852,1155 L844,1166 L850,1172 L857,1174','L'+n10[1:])
r('L877,1187 L877,1199 L889,1201 L897,1196 L908,1197 L913,1201 L918,1196 L920,1188','L'+n12[1:])
r('L937,1177 L945,1166 L945,1161 L937,1152','L'+n14[1:]+' L937,1152')
s=s.replace(f,g)
sub('L945,1166 L945,1161 L937,1152"','L945,1166 L945,1161 L941,1156 L937,1152"')
open(p,'w').write(s)
