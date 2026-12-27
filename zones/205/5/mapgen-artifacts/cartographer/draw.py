import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# north, west and south side: from the way to 205/2 round to the way to 205/16
A=P("""1280,944 1272,945 1264,953 1252,959 1243,959 1234,952 1234,937 1221,932 1212,923 1205,928 1190,928 1180,932 1178,941 1171,948 1135,946 1115,950 1103,947
1097,941 1101,915 1100,890 1097,881 1098,857 1106,849 1118,840 1121,831 1121,819 1114,810 1104,807 1095,809 1084,826 1076,826 1066,819 1035,815 1018,813 1006,807 998,803 991,807 984,815 972,817 960,823 940,822 928,824 917,825 904,820 838,820 812,822 797,819 778,829 750,829 738,836 726,835 716,829
708,827 701,831 698,840 703,850 711,857 706,873 702,890 702,920 713,925 726,942 730,952 727,963 710,979 707,992 709,1009 702,1015 702,1048 713,1055 726,1070 730,1081 727,1092 710,1108 707,1121 708,1138 702,1144 702,1166 713,1177 714,1186 711,1194 702,1203 704,1215 713,1219 728,1209 745,1214 760,1218 787,1219 794,1216
800,1205 812,1193 826,1189 836,1192 850,1212 868,1214 888,1217 902,1217 910,1210 930,1206 948,1205 957,1206 965,1212 976,1221 990,1228 1010,1231 1024,1233""")
# the rock inside the bend and the hall's east side: from 205/2 to 205/16
B=P("""1280,977 1270,976 1258,972 1243,972 1231,981 1212,982 1202,987 1193,996 1187,997 1181,991 1176,980 1165,973 1135,971 1108,976 1100,986 1097,993 1088,993 1074,983 1064,966 1062,947 1076,924 1077,900 1078,880 1060,851 1050,849 1018,850 1008,854 992,851 984,858 960,863 953,862 943,851 932,847 905,843 868,842 845,847
836,856 833,862 825,869 824,877 825,885 833,891 834,903 840,914 841,936 844,950 853,961 868,960 880,965 890,960 918,961 931,967 939,966 945,959 953,956 961,960 962,970 953,979 951,988 954,999 962,1005 962,1032 957,1037 957,1064 938,1079 934,1086 935,1098 942,1110 952,1120 961,1129 962,1160 957,1174 955,1194 966,1195 979,1190 990,1197 1005,1200 1024,1201""")
L={ # the shelf's front, open where people walk up
'ledge-n':"716,829 720,839 732,843 776,843 789,837",
'ledge-w1':"711,857 717,866 718,882 715,904 716,919 726,942",
'ledge-w2':"719,991 716,1010 715,1040 718,1055 726,1070",
'ledge-w3':"719,1120 716,1136 715,1163",
'ledge-s1':"728,1209 735,1203 748,1201 786,1203 799,1199 812,1193",
'ledge-s2':"864,1198 880,1202 910,1202 930,1206",
'ledge-e1':"942,1110 947,1124 949,1138 949,1165",
'ledge-e2':"949,1012 949,1038 946,1055",
'ledge-i1':"845,847 836,843 828,848 821,858 819,867 815,875 817,885 820,893 820,909",
'ledge-i3':"816,923 815,934 819,938 827,940",
'ledge-i4':"829,952 838,965 845,966 853,961",
'ledge-i5':"885,972 902,972 914,975 928,973 939,966"}
pit={
'wall-te7ae9':("hall","792,972 799,973 805,981 805,994 799,1001 789,997 788,989 791,980"),
'wall-t3e76c':("hall","850,1077 860,1079 869,1084 874,1095 873,1107 868,1113 860,1116 855,1124 835,1124 834,1113 843,1104 842,1090"),
'wall-pit-bend':("east-tunnel","1073,958 1080,955 1088,963 1100,965 1103,973 1094,977 1084,976 1074,969")}
rock={'wall-cone-tall':"824,1041 834,1040 841,1047 841,1057 835,1064 824,1064 817,1057 817,1048",
'wall-cone-small':"788,1077 793,1077 797,1084 795,1092 789,1093 784,1087 784,1081"}
f=lambda p:' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(p))
def ps(id,s,layer='walls',cls='rm-s-wall',z='',ex=''):
    p=P(s) if isinstance(s,str) else s
    return f'<path id="{id}" class="{cls}" data-layer="{layer}"{ex} d="{f(p)}{z}"/>'
# areas: cut at the north tunnel's mouth (x 845) and at the south passage
i=A.index((838,820)); j=A.index((948,1205)); a=B.index((845,847)); b=B.index((955,1194))
hole=lambda s:' '+f(P(s))+' Z'
def fl(id,p,holes=''): return f'<path id="{id}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{f(p)} Z{holes}"/>'
hall=[fl('floor-hall',A[i:j+1]+B[a:b+1][::-1],''.join(hole(s) for n,(g,s) in pit.items() if g=='hall')+''.join(map(hole,rock.values()))),
 ps('wall-hall-west',A[i:j+1]),ps('wall-hall-east',B[a:b+1])]+[ps(k,v) for k,v in L.items()]+[ps(k,v,z=' Z') for k,v in rock.items()]+[ps(k,v,z=' Z',ex=' data-pit="1"') for k,(g,v) in pit.items() if g=='hall']
k1=A.index((1097,941)); k2=B.index((1062,947))
nt=[fl('floor-north-tunnel',A[k1:i+1]+B[k2:a+1][::-1]),ps('wall-north-tunnel-n',A[k1:i+1]),ps('wall-north-tunnel-s',B[k2:a+1])]
et=[fl('floor-east-tunnel',A[:k1+1]+B[:k2+1][::-1],hole(pit['wall-pit-bend'][1])),ps('wall-east-tunnel-n',A[:k1+1]),ps('wall-east-tunnel-s',B[:k2+1]),ps('wall-pit-bend',pit['wall-pit-bend'][1],z=' Z',ex=' data-pit="1"'),
 '<path id="floor-way-2" class="rm-f-floor_field" data-layer="context" d="M1280,944 L1318,944 L1318,977 L1280,977 Z"/>']
sp=[fl('floor-south-tunnel',A[j:]+B[b:][::-1]),ps('wall-south-tunnel-s',A[j:]),ps('wall-south-tunnel-n',B[b:]),
 '<path id="floor-way-16" class="rm-f-floor_field" data-layer="context" d="M1024,1201 L1062,1204 L1062,1236 L1024,1233 Z"/>']
g=lambda i,n,e:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n'
t=open('drawing.svg').read()
out=(t.replace('</svg>',g('hall','Hall',hall)+g('north-tunnel','North tunnel',nt)+g('east-tunnel','East tunnel',et)+g('south-tunnel','South tunnel',sp)+'</svg>'))

cnt={}
def rn(m):
    k=m[1]
    if re.match('t[0-9a-f]{5}$',m[2]): return m[0]
    cnt[k]=cnt.get(k,0)+1; n=f'{k}-{cnt[k]}'; print(m[0],n); return f'id="{n}"'
out=re.sub(r'id="(floor|wall|ledge)-([^"]+)"',rn,out)
open('out/drawing.svg','w').write(out)
