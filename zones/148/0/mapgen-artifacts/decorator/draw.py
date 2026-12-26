import re
P='out/decor.svg'; s=open(P).read()
G={
'west-hall':'''<path id="bone-west" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M751,1047 L770,1048 L781,1048 L793,1053 L792,1060 L784,1064 L770,1065 L751,1066 L745,1064 L745,1059 L749,1057 L745,1054 L745,1049Z"/>
<path id="bone-east" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M849,1047 L832,1048 L819,1048 L808,1053 L808,1060 L817,1065 L832,1065 L849,1066 L855,1064 L855,1059 L851,1057 L855,1054 L855,1049Z"/>
<path id="bone-cracks" data-layer="landmarks" class="rm-s-decoration" d="M792,1056 L783,1055 L775,1058 M808,1056 L818,1057 L826,1054"/>
<path id="bone-splinters" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M783,1037 L788,1035 L792,1043 L787,1044Z M794,1027 L800,1024 L802,1031 L796,1033Z M787,1071 L796,1068 L799,1073 L790,1076Z M811,1081 L817,1078 L820,1085 L814,1087Z M822,1034 L829,1032 L831,1038 L825,1040Z"/>
<use id="crystal-1" data-layer="decorations" href="#rm-crystal" x="772" y="1072" width="20" height="32"/>
''',
'northeast-hall':'''<path id="water.pond" data-layer="water" class="rm-f-pond" d="M1208,800 L1206,810 L1200,815 L1195,826 L1195,838 L1204,846 L1205,852 L1208,857 L1211,865 L1219,866 L1220,854 L1227,849 L1228,842 L1238,836 L1237,827 L1233,816 L1226,810 L1224,800Z"/>
<path id="pond-edge" data-layer="water" class="rm-s-water_edge" d="M1208,800 L1207,807 Q1206,810 1204,812 L1202,813 Q1200,815 1199,818 L1196,823 Q1195,826 1195,829 L1195,835 Q1195,838 1197,840 L1202,844 Q1204,846 1204,849 L1205,849 Q1205,852 1206,854 L1206,854 Q1208,857 1209,860 L1211,865 M1224,800 L1225,807 Q1226,810 1228,812 L1231,814 Q1233,816 1234,819 L1236,824 Q1237,827 1237,830 L1238,833 Q1238,836 1235,838 L1231,840 Q1228,842 1228,845 L1227,846 Q1227,849 1225,851 L1222,852 Q1220,854 1220,857 L1219,866"/>
<path id="pond-rocks" data-layer="decorations" class="rm-f-rock" d="M1218,812 L1220,808 L1223,809 L1224,813Z M1203,841 L1205,837 L1208,838 L1209,841Z M1214,852 L1216,848 L1219,849 L1220,852Z"/>
''',
'east-tunnel':'''<circle id="idol-base" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1237" cy="929" r="5"/>
<circle id="idol" data-layer="landmarks" class="rm-f-ink" cx="1237" cy="929" r="1.5"/>
'''}
for g,b in G.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+b+m[2],s,flags=re.S); assert n==1
open(P,'w').write(s)
