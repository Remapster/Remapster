import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'\s*<path id="(pond|steps)-[^>]*/>','',s)
def sm(pts):
    o=''
    for i in range(len(pts)-1):
        a=pts[max(i-1,0)];b=pts[i];c=pts[i+1];d=pts[min(i+2,len(pts)-1)]
        o+=' C%.1f,%.1f %.1f,%.1f %d,%d'%(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c)
    return 'M%d,%d'%pts[0]+o
P=lambda t:[tuple(map(int,q.split(','))) for q in t.split()]
out=[]
def pond(n,shore,wall,edge=None):
    sh=P(shore)
    out.append(f'<path id="pond-{n}" data-layer="water" class="rm-f-pond" d="{sm(sh)}'+''.join(' L%d,%d'%q for q in P(wall))+' Z"/>')
    out.append(f'<path id="pond-{n}-edge" data-layer="decorations" class="rm-s-water_edge" d="{sm(P(edge) if edge else sh)}"/>')
pond('west','935,1083 941,1085 947,1083 954,1077 958,1071 957,1066 953,1062','949,1055 959,1049 952,1036 943,1031 934,1025 914,1030 903,1036 897,1049 901,1060 914,1069 928,1070')
pond('east','1101,995 1098,999 1098,1006 1102,1013 1108,1016 1114,1016','1118,1010 1119,1003 1123,994 1116,990 1106,992')
F={'north':(979,853,974,878,996,860,989,883,4),'middle-west':(990,1051,998,1074,1010,1043,1014,1071,5),
'middle-east':(1034,1042,1038,1069,1050,1038,1057,1062,5),'east-north':(1102,1064,1128,1056,1105,1079,1134,1077,5),
'east-south':(1104,1098,1134,1099,1102,1113,1128,1119,5),'south-west':(975,1127,998,1119,977,1143,1007,1142,5),
'south':(1034,1169,1038,1198,1051,1166,1057,1190,5)}
for n,f in F.items():
    k=f[8]
    for i in range(k):
        q=[round(f[j]+(f[j+4]-f[j])*i/(k-1)) for j in range(4)]
        out.append(f'<path id="steps-{n}-{i+1}" data-layer="stairs" class="rm-s-stair" d="M{q[0]},{q[1]} L{q[2]},{q[3]}"/>')
s=re.sub(r'(<g id="cave"[^>]*>)\s*',lambda m:m[1]+'\n'+'\n'.join(out)+'\n',s)
open(p,'w').write(s)
