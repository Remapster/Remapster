R=[([1032,873,1031.5,898],[(1032,876),(1032,882.5),(1031.5,888.7),(1031.3,895)]),
([1043.3,874,1042.7,899],[(1043.4,877.3),(1043.2,883.7),(1042.7,890),(1042.7,896.2)]),
([1017,911,1043,911.6],[(1020.5,911),(1027,911),(1033.2,911.5),(1039.6,912)]),
([1014,923.8,1041,924.6],[(1018,923.6),(1024.4,924),(1030.6,924.5),(1037,924.4)])]
s=''
for i,(l,e) in enumerate(R,1):
    s+=f'<g id="egg-rack-{i}">\n<path id="egg-rack-{i}-line" data-layer="decorations" class="rm-s-decoration" d="M{l[0]},{l[1]} L{l[2]},{l[3]}"/>\n'
    for j,(x,y) in enumerate(e,1): s+=f'<circle id="egg-rack-{i}-egg-{j}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="2"/>\n'
    s+='</g>\n'
p='out/decor.svg'; t=open(p).read()
t=t.replace('data-name="H-7 chamber">\n','data-name="H-7 chamber">\n'+s)
X,Y=900,926
t=t.replace('data-name="G-7 chamber">\n',f'data-name="G-7 chamber">\n<use id="pit-drop" data-layer="decorations" href="#rm-one-way" x="{X-44}" y="{Y-21}" width="112" height="40" transform="rotate(-90 {X} {Y})"/>\n')
open(p,'w').write(t)
