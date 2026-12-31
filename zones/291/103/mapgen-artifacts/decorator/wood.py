import subprocess,re
s=open('out/decor.svg').read()
s=re.sub(r'<use id="bush-[^>]*/>\n?','',s); s=re.sub(r'<path id="wood-[^>]*/>\n?','',s)
open('out/decor.svg','w').write(s)
# points are px of the 448,320 texture crop
def d(p): return 'M'+' L'.join(f'{x+448} {y+320}' for x,y in p)+' Z'
ne=[(685,255),(700,300),(740,380),(830,420),(890,470),(890,560),(940,625)]
s_=[(700,1070),(700,1000),(620,965),(480,965),(385,1000),(400,1110)]
sw=[(260,1090),(290,1030),(310,920),(290,830),(210,800)]
W={
'wood-bamboo':('bamboo',[(90,290),(190,250),(310,180),(480,90),(560,130),(620,250)]+ne+[(1005,640),(1000,700),(1025,850),(980,990),(910,1100),(770,1165)]+s_+[(390,1135)]+sw+[(190,780),(130,690),(55,600),(35,450)]),
'wood-bush-north-east':('bush',ne+[(1035,590),(1000,460),(960,350),(945,215),(770,160)]),
'wood-bush-south-west':('bush',sw+[(110,850),(100,920),(140,1035)]),
'wood-bush-south':('bush',s_+[(520,1130),(640,1125)]),
}
for i,(t,p) in W.items():
    subprocess.run(['./mgpy','svgq.py','add','clearing',f'<path id="{i}" data-layer="decorations" class="rm-s-wood" data-tree="{t}" d="{d(p)}"/>'],check=True)
