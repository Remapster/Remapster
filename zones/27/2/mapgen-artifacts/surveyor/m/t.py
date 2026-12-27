import json
p='out/trim.json'; d=json.load(open(p)); t=d['trims'][0]
cut=[o for o in t['ops'] if o['op']=='cut'][:1]
n=[]
def a(b,h,w): n.append(dict(op='notfloor',box=b,h=h,why=w))
W=[0,0,512,512]
a(W,[9,27],'tops of lintels, door frames and pillar capitals, and the top of the shaft at C-8: the highest walked floor is at 6 to 7 yalm')
a(W,[3.4,5.4],'tops of the arches over the mouths of the halls, capitals and lamp brackets: walked floor lies at 0 or 6, with only ladders between')
o='water outlets high in the hall walls at 8.4 yalm, dry: no stair or ladder leads up'
a([88,184,236,232],[8.2,8.9],o); a([88,280,206,328],[8.2,8.9],o); a([280,206,328,241],[8.2,8.9],o)
r='ribs across the ceiling of the sewer tunnels, walked floor there is at 0'
a([218,234,262,310],[6,7.2],r); a([262,280,312,293],[6,7.2],r); a([298,72,372,104],[6,7.2],r); a([345,164,424,282],[6,7.2],r)
s='small water outlets in the walls of the small rooms, 2 to 8 yalm up: no way to reach them'
a([306,50,334,72],[1.9,8.3],s); a([242,210,270,232],[1.9,8.3],s); a([306,274,334,302],[1.9,8.3],s); a([402,146,430,170],[1.9,8.3],s)
t['ops']=cut+n
json.dump(d,open(p,'w'),indent=1)
