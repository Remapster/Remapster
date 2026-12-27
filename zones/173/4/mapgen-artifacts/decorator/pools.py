import re
s=open('drawing.svg').read(); o=open('out/decor.svg').read()
d=dict(re.findall(r'<path id="wall-(\d+)" class="rm-s-water_edge"[^>]* d="([^"]+)"',s))
def ring(t): return 'M'+' L'.join(t.split())+' Z'
d['10']=ring('852,1155 857,1149 863,1150 866,1164 863,1171 857,1174 850,1172 844,1166')
d['12']=ring('877,1187 880,1180 879,1169 887,1171 895,1178 910,1178 914,1183 920,1188 918,1196 913,1201 908,1197 897,1196 889,1201 877,1199')
d['14']=ring('937,1177 931,1178 926,1175 926,1165 931,1158 941,1156 945,1161 945,1166')
def f(m):
    if m[3]!=d[m[1]]: print('outline changed',m[1])
    return f'<path id="water-pool-{m[1]}" class="rm-f-pond" data-layer="water" d="{d[m[1]]}"/>'
o,n=re.subn(r'<path id="water-pool-(\d+)" class="(rm-f-water)" data-layer="water" d="([^"]+)"/>',f,o)
o=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+open('style/tokens.css').read().rstrip()+'\n'+m[2],o,flags=re.S)
open('out/decor.svg','w').write(o); print(n,len(d))
