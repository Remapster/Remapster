import re
# base x, y (px, read from the texture map), size factor
C=[(682,1040,1.1),(706,1110,.9),(734,1186,1.1),(786,1242,.95),(822,1276,1),(800,1308,1.1),(821,1380,.9),(849,1412,1),(835,1466,1),
(1352,1094,.9),(1296,1134,1.1),(1294,1206,1),(1264,1240,.95),(1174,1250,1.1),(1239,1374,1),(1223,1408,.9),(1163,1450,1.1)]
s=open('out/decor.svg').read()
s=re.sub(r'<use id="crystal-.*?/>\n','',s)
L=''
for i,(x,y,k) in enumerate(sorted(C,key=lambda c:c[1]),1):
    L+=f'<use id="crystal-{i}" data-layer="decorations" href="#rm-crystal" x="{x-10*k:g}" y="{y-30*k:g}" width="{20*k:g}" height="{32*k:g}"/>\n'
s=s.replace('data-name="Arena">\n','data-name="Arena">\n'+L)
open('out/decor.svg','w').write(s)
