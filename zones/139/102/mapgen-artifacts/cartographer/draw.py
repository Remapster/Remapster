north=[(1652,852),(1634,828),(1592,809),(1548,795),(1494,780),(1470,762),(1448,741),(1420,739),(1388,761),(1356,791),(1328,801),(1240,796),(1214,801),(1204,824),(1182,836),(1148,838),(1128,827),(1112,810),(1050,805),(1024,800),(992,802)]
south=[(992,906),(1024,905),(1050,916),(1064,932),(1080,942),(1112,951),(1144,961),(1170,963),(1190,954),(1240,931),(1262,918),(1280,908),(1345,908),(1392,908),(1414,918),(1448,942),(1455,961),(1486,984)]
a=[(1486,984),(1524,1004),(1570,1004),(1591,998)]
se=[(1591,998),(1622,984),(1636,962),(1655,940)]
b=[(1655,940),(1662,911),(1660,881),(1652,852)]
P=lambda p:"M"+" L".join(f"{x},{y}" for x,y in p)
ring=south+a[1:]+se[1:]+b[1:]+north[1:]
ctx=[(992,802),(960,800),(928,800),(928,922),(960,909),(992,906)]
W=lambda i,p:f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{P(p)}"/>\n'
g='<g id="horlais-peak" data-name="Horlais Peak">\n'
g+=f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{P(ring)} Z"/>\n<path id="floor-2" class="rm-f-floor_field" data-layer="context" data-covered="no" d="{P(ctx)} Z"/>\n'
g+=W("wall-1",south)+W("wall-tc1d5a",a)+W("wall-2",se)+W("wall-t85554",b)+W("wall-3",north)+'</g>\n'
s=open('out/drawing.svg').read()
if '<g id="horlais' in s: s=s[:s.index('<g id="horlais')]+'</svg>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
