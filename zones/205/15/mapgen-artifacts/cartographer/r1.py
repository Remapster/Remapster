s=open("scratch/build.py").read()
a=s.index(' fl("floor-5"'); b=s.index(' fl("floor-6"')
s=s[:a]+s[b:]
a=s.index(' ln("wall-1"'); b=s.index(' ln("wall-t2931d"')
s=s[:a]+s[b:]
a=s.index(' ln("ledge-t6f324"'); b=s.index('])]\ns=open')
s=s[:a]+''' hole("ledge-t6f324",NW+BW[1:]+r(SW)[1:]+["1033,940"]),
 hole("ledge-t8e4bd",NE+["1139,986"]+r(SE)[1:]+r(BE)[1:-1])'''+s[b:]
s=s.replace('g=[("north','def hole(i,p): return f\'<polygon id="{i}" class="rm-s-wall" data-layer="walls" data-hole="1" points="{" ".join(p)}"/>\'\ng=[("north',1)
s=s.replace('viewBox="0 0 2048 2048">','')
open("scratch/build.py","w").write(s)
