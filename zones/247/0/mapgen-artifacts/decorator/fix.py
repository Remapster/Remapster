s=open('scratch/build.py').read()
def r(a,b):
  global s
  assert a in s,a
  s=s.replace(a,b)
r("'874,844 902,848'","'M877,825 L905,851 M904,824 L878,852'")
r("'759,926 787,934'","'M761,909 L789,936 M788,910 L762,935'")
r('''<polyline id="windmill.{k}.sails" data-layer="landmarks" class="rm-s-building" points="{sail}"/>''','''<path id="windmill.{k}.sails" data-layer="landmarks" class="rm-s-building" d="{sail}"/>''')
# sails before the cabin
i=s.index("  a(f'<polygon id=\"windmill"); j=s.index("  a(f'<path id=\"windmill"); k=s.index("\n",j)+1
s=s[:i]+s[j:k]+s[i:j]+s[k:]
r('<polyline id="stall.west" data-layer="decorations" class="rm-s-decoration"','<polygon id="stall.west" data-layer="decorations" class="rm-f-paper rm-s-decoration"')
r('<polyline id="stall.east" data-layer="decorations" class="rm-s-decoration" points="1397,836 1403,846 1411,840"','<polygon id="stall.east" data-layer="decorations" class="rm-f-paper rm-s-decoration" points="1397,836 1403,846 1411,840 1405,831"')
r("(1312,774,","(1305,776,"); r("(1430,868,","(1435,874,"); r("(738,954,","(728,962,"); r("(706,944,","(700,944,")
r("'Western Altepa Desert'","'Western\\nAltepa Desert'")
open('scratch/build.py','w').write(s)
