import re
W='rm-s-wall_built'
G=[("main-hall","Main Hall",[
 ("floor","floor-1","M820,957 L803,957 L803,899 L861,899 L861,957 L844,957 L844,980 L867,980 L867,963 L925,963 L925,1021 L908,1021 L908,1044 L963,1044 L963,995 L1012,995 L1012,898 L1036,898 L1036,995 L1085,995 L1085,1044 L1140,1044 L1140,1021 L1123,1021 L1123,963 L1181,963 L1181,1021 L1164,1021 L1164,1068 L1085,1068 L1085,1116 L1077,1116 L1077,1141 L1087,1151 C1071,1168 1048,1178 1024,1178 C1000,1178 977,1168 961,1151 L971,1141 L971,1116 L963,1116 L963,1068 L884,1068 L884,1021 L867,1021 L867,1004 L820,1004 Z"),
 ("w","wall-t7206d","M1012,960 L1012,995 L963,995 L963,1044 L908,1044 L908,1021"),
 ("w","wall-t99a4a","M1036,960 L1036,995 L1085,995 L1085,1044 L1140,1044 L1140,1021"),
 ("w","wall-tca813","M884,1021 L884,1068 L963,1068 L963,1116 L971,1116"),
 ("w","wall-t32d52","M1164,1021 L1164,1068 L1085,1068 L1085,1116 L1077,1116"),
 ("w","ledge-taf043","M971,1116 L1005,1116 L1005,1126 A19,19 0 0 0 1043,1126 L1043,1116 L1077,1116")]),
("south-terrace","South Terrace",[
 ("w","wall-t9d5eb","M1077,1116 L1077,1141 L1087,1151 C1071,1168 1048,1178 1024,1178 C1000,1178 977,1168 961,1151 L971,1141 L971,1116")]),
("north-stairs","North Stairs",[
 ("w","wall-t83f0e","M1029,960 L1036,960 L1036,898 L1012,898 L1012,960 L1019,960")]),
("west-corridor","West Corridor",[
 ("w","auto","M928,1044 L928,1051"),("w","auto","M928,1061 L928,1068")]),
("east-corridor","East Corridor",[
 ("w","auto","M1120,1044 L1120,1051"),("w","auto","M1120,1061 L1120,1068")]),
("west-chamber","West Chamber",[
 ("w","wall-t52588","M867,987 L867,963 L925,963 L925,1021 L901,1021"),
 ("w","wall-t0a7c9","M891,1021 L867,1021 L867,997")]),
("east-chamber","East Chamber",[
 ("w","wall-t90846","M1157,1021 L1181,1021 L1181,963 L1123,963 L1123,1021 L1147,1021")]),
("northwest-corridor","Northwest Corridor",[
 ("w","wall-tec231","M844,957 L844,980 L867,980"),
 ("w","wall-t02998","M820,957 L820,1004 L867,1004")]),
("northwest-chamber","Northwest Chamber",[
 ("w","wall-t464ef","M837,957 L861,957 L861,899 L803,899 L803,957 L827,957")])]
s=open('out/drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'
n=0
for g,name,ps in G:
  s+=f'<g id="{g}" data-name="{name}">\n'
  for k,i,d in ps:
    if i=='auto': n+=1; i=f'wall-{n}'
    s+=f'<path id="{i}" class="{"rm-f-floor_built" if k=="floor" else W}" data-layer="{"floor-L0" if k=="floor" else "walls"}" d="{d}"/>\n'
  s+='</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
