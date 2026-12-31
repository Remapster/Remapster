import re,subprocess
G={k:[] for k in['north-west-ground','north-east-ground','west-ground','south-east-ground','south-ground']}
n=['north-west-ground','north-east-ground','west-ground','south-east-ground','south-ground']
for g,(x,y) in zip(n,[(736,656),(1184,464),(800,912),(1248,912),(992,1360)]):
    k=g[:-7]
    sq=' '.join(f'M{x+a*5-1.5},{y+b*5-1.5} h3 v3 h-3 Z' for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)])
    dg=' '.join(f'M{x+a*5},{y+b*5} L{x+a*10},{y+b*10}' for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)])
    G[g]+=[f'<path id="small-ruin-{k}" data-layer="landmarks" class="rm-f-ink" d="{sq}"/>',
     f'<path id="small-ruin-{k}-walls" data-layer="landmarks" class="rm-s-building" d="{dg}"/>']
def pil(g,i,x,y): G[g].append(f'<rect id="pillar-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x-2}" y="{y-2}" width="4" height="4"/>')
for i,(x,y) in enumerate([(1091,1459),(1091,1478),(1091,1488),(1091,1498),(1117,1478),(1104,1555),(1062,1478),(1142,1427)]): pil('south-ground',i+1,x,y)
for i,(x,y) in enumerate([(1174,1033),(1267,1091)]): pil('south-east-ground',i+9,x,y)
for i,(x,y) in enumerate([(1171, 973), (1174, 1014), (1174, 1053), (1190, 1107), (1232, 1091), (1251, 1110), (1267, 1110), (1270, 982), (1290, 982), (1302, 1037), (1302, 1101), (1309, 1011), (1322, 1082)]): pil('south-east-ground',i+13,x,y)
for i,(x,y) in enumerate([(1290,551),(1309,551)]): pil('north-east-ground',i+11,x,y)
gr=[(1301,522),(1301,530),(1307,522),(1307,530),(1315,530),(1311,633),(1318,633),(1304,648),(1310,648)]
G['north-east-ground'].append('<path id="graves" data-layer="decorations" class="rm-s-detail" d="'+' '.join(f'M{x},{y} L{x},{y+3}' for x,y in gr)+'"/>')
S={1:(22,73,46,75),2:(16.5,55,35,57)}
# foot at the trunk seen in the texture map
T={'north-west-ground':[(2,866,524,1,0),(1,800,585,1,0),(2,829,602,.95,1),(1,929,598,.92,1),(2,934,656,1,0),(2,853,669,1.05,1),(2,876,729,1,0)],
'north-east-ground':[(2,1233,456,.95,0),(2,1261,474,1.05,1),(1,1236,545,1,0),(1,1259,592,1.05,1),(2,1205,663,1,0),(2,1286,524,.95,1),(2,1331,652,.95,0)],
'west-ground':[(2,857,902,1,0),(1,922,970,1,1),(2,943,988,.95,0),(2,881,995,1,0),(2,940,1038,1,1),(1,911,1060,1.05,0),(2,929,1084,1,1),(1,904,1118,.95,0),(2,1002,1032,.95,0),(2,980,1051,1,1),(2,848,1147,1,0),(2,876,1172,.95,1)]}
for g,l in T.items():
  for i,(v,x,y,k,m) in enumerate(sorted(l,key=lambda t:t[2])):
    a,b,w,h=[q*k for q in S[v]]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    G[g].append(f'<use id="tree-{g[:-7]}-{i+1}" data-layer="decorations" href="#rm-tree-bare-{v}" x="{x-a:.1f}" y="{y-b:.1f}" width="{w:.1f}" height="{h:.1f}"{t}/>')
s=open('decor.svg').read()
s=re.sub(r'<(?:rect|path|use) id="(?:small-ruin|pillar|graves|tree)[^>]*/>\n','',s)
for g,l in G.items(): s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
