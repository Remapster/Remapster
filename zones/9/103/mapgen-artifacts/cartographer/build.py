hallN="L1011,780 L1004,776 L996,771 L994,767 L996,764 L995,758 L991,755 L987,755 L984,742 L987,729 L991,729 L995,726 L996,720 L994,717 L1004,708 L1017,703 L1018,707 L1021,709 L1027,709 L1030,707 L1031,703 L1044,708 L1054,717 L1052,720 L1053,726 L1057,729 L1061,729 L1064,742 L1061,755 L1057,755 L1053,758 L1052,764 L1054,767 L1052,771 L1044,776 L1037,780"
eastHall="L1037,968 L1053,974 L1065,983 L1074,995 L1080,1009 L1082,1024 L1080,1039 L1074,1053 L1065,1065 L1053,1074 L1037,1080"
westHall="L1011,1080 L995,1074 L983,1065 L974,1053 L968,1039 L966,1024 L968,1009 L974,995 L983,983 L995,974 L1011,968"
cham="L1037,1139 L1120,1139 L1120,1120 L1184,1120 L1184,1184 L1120,1184 L1120,1165"
hole="1024,732 1031,735 1034,742 1031,749 1024,752 1017,749 1014,742 1017,735"
dome="1042,742 1041,749 1037,755 1031,759 1024,760 1017,759 1011,755 1007,749 1006,742"
plat="M1145,1146 L1145,1138 L1172,1138 L1172,1166 L1145,1166 L1145,1158"
P=lambda s:"L".join([""]+s.split())[1:]
M=lambda s:"M"+s[1:]
def p(i,l,d,c="rm-s-wall_built",x=""): return f'<path id="{i}" class="{c}" data-layer="{l}"{x} d="{d}"/>'
domefloor="M1014,742 A10,10 0 0 1 1034,742 L1042,742 A18,18 0 0 1 1006,742 Z"
F='rm-f-floor_built'
groups=[("halls","Halls and corridors",[
 p("floor-1","floor-L0","M883,960 L909,960 L909,1139 L1011,1139 "+westHall+" "+hallN+" "+eastHall+" "+cham+" L883,1165 Z "+domefloor+" "+plat+" Z",F,' fill-rule="evenodd"')]),
 ("north-hall","North hall",[
 p("wall-t4b355","walls",M(hallN)),
 p("wall-t105c2","walls","M1014,742 A10,10 0 0 1 1034,742 A10,10 0 0 1 1014,742 Z"),
 p("wall-1","walls","M1034,742 L1042,742 A18,18 0 0 1 1006,742 L1014,742")]),
 ("great-hall","Hall of the lift",[
 p("wall-t6415c","walls","M1037,780 "+eastHall+" "+cham),
 p("wall-tacdf9","walls","M909,1047 L909,1139 L1011,1139 "+westHall+" L1011,780")]),
 ("exit-chamber","Chamber of the platform",[
 p("floor-2","floor-L1",plat+" Z",F),
 p("ledge-t5fd5a","walls","M1132,1146 L1145,1146 L1145,1138 L1172,1138 L1172,1166 L1145,1166 L1145,1158 L1132,1158")]),
 ("west-corridor","West corridor",[
 p("wall-ta8943","walls","M883,1041 L883,1165 L1120,1165"),
 p("wall-2","walls","M883,1041 L891,1042 L900,1047 L909,1047","rm-s-wall"),
 p("wall-t1a8c4","walls","M883,1041 L883,960 L909,960 L909,1047",x=' data-unreached="1"')])]
s=open('drawing.svg').read()
b="".join(f'<g id="{g}" data-name="{n}">\n'+"\n".join(e)+"\n</g>\n" for g,n,e in groups)
open('out/drawing.svg','w').write(s.replace("</svg>",b+"</svg>"))
