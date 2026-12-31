import sys
n=[f'<path data-layer="stairs" class="rm-s-stair" d="M1002,{y} L1046,{y}"/>' for y in range(1180,1276,5)]
n=[f'<path data-layer="stairs" class="rm-s-stair" d="M1002,{y} L1046,{y}"/>' for y in range(1170,1276,5)]
s=[f'<path data-layer="stairs" class="rm-s-stair" d="M1012,{y} L1036,{y}"/>' for y in range(1518,1549,5)]
d=['<circle id="platform-disc" data-layer="landmarks" class="rm-s-building" cx="1024" cy="1578" r="20"/>',
'<circle id="platform-disc-inner" data-layer="landmarks" class="rm-s-detail" cx="1024" cy="1578" r="11"/>']
t=open('out/decor.svg').read()
t=t.replace('data-name="Arena">\n','data-name="Arena">\n'+'\n'.join(s+d)+'\n').replace('data-name="North way">\n','data-name="North way">\n'+'\n'.join(n)+'\n')
open('out/decor.svg','w').write(t)
