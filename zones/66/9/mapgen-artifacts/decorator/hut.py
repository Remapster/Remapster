p='out/decor.svg';t=open(p).read()
new='''<path id="hut-deck" data-layer="landmarks" class="rm-s-decoration" d="M1079,1065 L1079,1057 L1097,1057 L1097,1067"/>
<path id="hut-body" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1019,1064 L1027,1061 L1033,1061 L1040,1064 L1047,1064 L1053,1062 L1059,1062 L1072,1064 L1080,1066 L1096,1067 L1098,1070 L1092,1072 L1073,1073 L1040,1073 L1033,1071 L1021,1071 Z"/>
<circle id="hut-dome" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1056" cy="1078" r="12"/>
<circle id="hut-chimney" data-layer="landmarks" class="rm-s-decoration" cx="1056" cy="1078" r="3"/>
'''
k='<g id="north-yard" data-name="North yard">\n'
assert t.count(k)==1 and 'hut-' not in t
open(p,'w').write(t.replace(k,k+new))
