import re,json
p='out/drawing.svg'; s=open(p).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+d,s); assert n==1,i
m=lambda d: re.sub(r'(\d+),(\d+)',lambda k:f'{2048-int(k[1])},{k[2]}',d)
# floors; each neck belongs to the corridor's floor
setd('floor-1','M995,835 L1053,835 L1053,893 L995,893 Z')
wc='M995,860 L990,860 L990,852 L948,852 L948,894 L956,894 L956,899 L964,899 L964,894 L972,894 L972,876 L990,876 L990,868 L995,868 Z'
setd('floor-2',wc); setd('floor-3',m(wc))
setd('floor-6','M1020,893 L1020,898 L1012,898 L1012,958 L1020,958 L1020,963 L1012,963 L1012,995 L1036,995 L1036,963 L1028,963 L1028,958 L1036,958 L1036,898 L1028,898 L1028,893 Z')
W={
'wall-t7afc3':'M990,860 L995,860 L995,835 L1053,835 L1053,860 L1058,860',
'wall-t328f4':'M990,860 L990,852 L948,852 L948,894 L956,894',
'wall-tc7b3e':'M990,868 L990,876 L972,876 L972,894 L964,894',
'wall-t19557':'M990,868 L995,868 L995,893 L1020,893 L1020,898',
'wall-t8040e':'M956,894 L956,899 L931,899 L931,957',
'wall-t4bfb2':'M964,894 L964,899 L989,899 L989,957 L931,957',
'wall-t223c3':'M1020,898 L1012,898 L1012,958 L1020,958',
'wall-t556e2':'M1020,958 L1020,963 L1012,963 L1012,995 L963,995 L963,1052 L971,1052'}
for k,v in W.items(): setd(k,v)
for a,b in {'wall-t6befd':'wall-t328f4','wall-t7c8ef':'wall-tc7b3e','wall-t4990c':'wall-t19557','wall-t6785c':'wall-t8040e','wall-t2eab3':'wall-t4bfb2','wall-tb409c':'wall-t223c3','wall-tf4819':'wall-t556e2'}.items(): setd(a,m(W[b]))
open(p,'w').write(s)
ids=list(W)+['wall-t6befd','wall-t7c8ef','wall-t4990c','wall-t6785c','wall-t2eab3','wall-tb409c','wall-tf4819','floor-1','floor-2','floor-3','floor-6']
json.dump([{"id":"F002","reply":"fixed","text":"All six doorways are now necks 5 px long and 8 px wide, where the data has them: (992, 864), (1056, 864), (960, 896), (1088, 896), (1024, 896) and (1024, 960). The rooms on both sides stand apart, and their floors end at the neck. The south wall of the north chamber is back on its floor edge at y 893.","changed":ids}],open('out/replies.json','w'),indent=1)
H=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('single-walls','door-openings')]
H.append({"id":"door-necks","for":["decorator","reviewer"],"text":"Each doorway is a neck 5 px long and 8 px wide between two spaces that stand apart, as in the data and on the other maps of the zone (F002). _22i is a lid in the floor, not an opening.","applies_to":{"box":[948,852,1100,967]}})
json.dump(H,open('out/handoff.json','w'),indent=1)
