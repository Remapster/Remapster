# east half by hand, west half mirrored at x=1024
import re
M=lambda p:[(2048-x,y) for x,y in p]
R=lambda p:p[::-1]
def P(s): return [tuple(map(int,a.split(","))) for a in s.split()]
def d(p,z=False): return "M"+" L".join(f"{x},{y}" for x,y in p)+(" Z" if z else "")
# upper storey
ringin=P("1038,751 1038,678 1044,663 1050,656 1064,650 1083,656 1101,665 1117,676 1132,689 1146,704 1157,721 1166,739 1172,758 1178,791 1181,796 1187,798 1216,798")
platN=P("1216,838 1198,838 1190,841 1187,847 1187,858 1178,862 1167,861 1155,857 1071,808")
hubE=P("1071,808 1072,797 1070,790 1077,783 1079,774 1077,766 1071,761 1051,758 1038,751")
hubS=P("1061,835 1056,833 1048,839 1041,841 1038,851 1032,857 1024,860") 
hubS=hubS+R(M(hubS))[1:]
X=(1133,876)
arc=[X]+P("1123,893 1112,905 1100,916 1087,925 1072,932 1056,937 1040,941 1024,942")
arc=arc+R(M(arc))[1:]
pitE=ringin+platN+hubE[1:-1]
pitS=arc+hubS[::-1]
ringout=P("1024,400 1046,400 1046,592 1041,595 1038,607 1052,608 1074,612 1097,620 1120,631 1143,647 1148,651 1142,658 1141,665 1144,673 1151,679 1160,681 1168,678 1175,679 1190,702 1200,721 1212,717 1221,741 1209,745 1213,765 1216,782 1216,798")
sideE=P("1216,838 1216,866 1205,866 1205,876 1216,880 1229,872 1262,872 1304,830 1304,798 1347,798 1347,848 1280,915 1229,915 1216,908 1205,911 1202,926 1192,924 1187,918")
ledge=P("1187,918 1181,910 1146,888 1140,880")+[X]
hid=[X]+P("1139,865 1187,865 1187,918")
# lower storey
arena=P("1187,918 1187,943 1180,943 1173,947 1169,953 1168,961 1169,968 1174,975 1181,979 1187,979 1186,1011 1182,1032 1175,1052 1165,1071 1152,1090 1146,1086 1139,1085 1131,1086 1125,1091 1121,1097 1119,1104 1121,1111 1126,1118 1106,1131 1086,1140 1060,1149")
ramp=P("1060,1149 1060,1113 1052,1106 1044,1113 1045,1150 1042,1172 1044,1212 1043,1232 1038,1240 1038,1256 1041,1265 1046,1268 1046,1652 1024,1652")
out=[]
def grp(i,n,items):
    out.append(f'<g id="{i}" data-name="{n}">')
    for id_,cl,layer,p,z,extra in items:
        out.append(f'<path id="{id_}" class="{cl}" data-layer="{layer}"{extra} d="{d(p,z)}"/>')
    out.append('</g>')
F,W="rm-f-floor_built","rm-s-wall_built"
half=ringout[1:]+R(ringin)[:-1]                       # corridor, ring, bridge
sideloop=R(platN)[1:]                                   # hub to 1216,838
galE=half+R(hubE)[:-1]+R(platN)+sideE[1:]+R(hid)[1:-1]+[X]+hubS[:7]
gal=galE+R(M(galE))[1:]
arenafl=R(hid)[:0]+[X]+hid[1:]+arena[1:]+ramp[1:]
arenafl=arenafl+R(M(arenafl))[1:]+R(arc)[1:-1]
bar=ledge+hid[1:3]
grp("gallery","Gallery",[
 ("floor-1",F,"floor-L0",gal,1,""),
 ("floor-2",F,"floor-L1",bar,1,""),
 ("floor-3",F,"floor-L1",M(bar),1,""),
 ("wall-tc1710",W,"walls",R(M(ringout))[:-1]+ringout[1:],0,""),
 ("wall-td628f",W,"walls",sideE,0,""),
 ("wall-tfef0c",W,"walls",M(sideE),0,""),
 ("ledge-t893bd",W,"walls",pitE,1,' data-pit="1"'),
 ("ledge-t6340d",W,"walls",M(pitE),1,' data-pit="1"'),
 ("ledge-1",W,"walls",pitS,1,' data-pit="1"'),
 ("ledge-taef01",W,"walls",ledge,0,""),
 ("ledge-t8831d",W,"walls",M(ledge),0,"")])
grp("arena","Arena",[
 ("floor-4",F,"floor-L0",arenafl,1,""),
 ("wall-t8f183",W,"walls",arena,0,""),
 ("wall-t65fb2",W,"walls",M(arena),0,""),
 ("wall-1",W,"walls-hidden",hid,0,""),
 ("wall-2",W,"walls-hidden",M(hid),0,"")])
grp("south-corridor","South corridor",[
 ("wall-t75559",W,"walls",ramp[:-1]+R(M(ramp))[1:],0,"")])
s=open("drawing.svg").read()
s=re.sub(r"</svg>\s*$","\n".join(out)+"\n</svg>\n",s)
open("out/drawing.svg","w").write(s)
