import re,json
p='out/drawing.svg';s=open(p).read()
s=s.replace(' data-unreached="1"','')
s,n=re.subn(r'  <path id="wall-t(41b74|47797|cf746|8141e)"[^>]*/>\n','',s);assert n==4
a='d="M1121,880 L1144,880 ';assert a in s
s=s.replace(a,'d="M1144,880 ')
b='L1144,952 L1144,912 L1121,912"/>\n';assert b in s
assert 'wall-61"' not in s and 'wall-62"' not in s
w='  <path id="wall-%d" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'
s=s.replace(b,'L1144,952 L1144,912"/>\n'+w%(61,'M1121,880 L1152,880 L1152,888')+w%(62,'M1121,912 L1152,912 L1152,904'))
open(p,'w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='hall-pillars']
for e in h:
  if e['id']=='crossings-two-levels': e['text']=e['text'].replace('with paler walls (F-03), dashed under the bridge','with solid walls, dashed only under the bridge, as on map 13')
  if e['id']=='crossings-two-levels-south': e['text']=e['text'].replace('with paler walls','with solid walls, dashed only under the bridge')
  if e['id']=='stone-gate':
    e['text']='The way east of the stone platform ends at a closed wooden door at x 1152, so the wall is closed there. It is 16 px wide as in the data, not as wide as on the game map. The strips of 8 px on both sides of it, x 1121 to 1152, y 880 to 888 and 904 to 912, are open gaps down to the canal bed: fill both with canal water. This takes back what this entry said before, that they are masonry.'
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"You are right: in the 3D view there is an open gap beside the railing on both sides. The walls at y 880 and y 912 now run on to x 1152 and join the closed end of the way, so each strip is closed. The way is as it was. The handoff stone-gate now asks the decorator for water in both strips.","changed":["wall-49","wall-61","wall-62"]},
{"id":"F003","reply":"fixed","text":"The four pillars are taken out, and the handoff about them too.","changed":["wall-t41b74","wall-t47797","wall-tcf746","wall-t8141e"]},
{"id":"F004","reply":"fixed","text":"At both crossings the sides of the lower way are solid within the basin and dashed only under the walk. The fade starts past the basin's wall.","changed":["wall-12","wall-13","wall-14","wall-15","wall-16","wall-17","wall-22","wall-23","wall-24","wall-25","wall-26","wall-27"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r0','round r1').replace('First drawing; there were no remarks and no findings.','''Round r1 answers three findings; there were no remarks.
- F001: the strips beside the way east of the stone platform are canal. The walls at y 880 and y 912 now run to x 1152 and close them.
- F003: the four pillars by the hall are taken out, as on the other maps of the zone.
- F004: the lower way at both east crossings has solid sides, dashed only under the bridge, as on map 13.''')
r=r.replace('with paler walls','with solid walls, dashed under the bridge').replace('- All four pillars by the hall are drawn; the game map shows two.','- The four pillars by the hall are left out.')
open('out/report.md','w').write(r)
