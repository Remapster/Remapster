import re
def fl(i,name,horiz,ps,a,b):
    o=[f'<g id="{i}" data-name="{name}" data-layer="stairs">']
    for n,p in enumerate(ps,1):
        pts=f"{a},{p} {b},{p}" if horiz else f"{p},{a} {p},{b}"
        o.append(f'<polyline id="{i}-{n}" class="rm-s-stair" data-layer="stairs" points="{pts}"/>')
    return "\n".join(o+["</g>"])
def tp(i,x,y):
    return (f'<rect id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" x="{x-10}" y="{y-10}" width="20" height="20"/>\n'
            f'<circle id="{i}-disc" class="rm-s-building" data-layer="landmarks" cx="{x}" cy="{y}" r="5"/>')
S=[1173,1178,1183,1188,1193]
add={"west-halls":[fl("stairs-northwest","Northwest stairs",0,[886,891,896,901,906],854,874),fl("stairs-southwest","Southwest stairs",1,S,950,970),tp("teleporter-west",832,1184)],
"east-halls":[fl("stairs-northeast","Northeast stairs",0,[1142,1147,1152,1157,1162],854,874),fl("stairs-southeast","Southeast stairs",1,S,1078,1098),tp("teleporter-east",1216,1184)],
"middle-halls":[fl("stairs-middle","Middle stairs",1,[982,987,992,997,1002],1014,1034),tp("teleporter-middle",1024,1056)]}
s=open("decor.svg").read()
for g,v in add.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+"\n".join(v)+"\n",s); assert n==1
open("out/decor.svg","w").write(s)
