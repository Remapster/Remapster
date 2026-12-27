import re,subprocess
def h(ys,x0,x1): return " ".join(f"M{x0},{y} L{x1},{y}" for y in ys)
def v(xs,y0,y1): return " ".join(f"M{x},{y0} L{x},{y1}" for x in xs)
R=range
F={
"west-corridor":[("stairs.west.1",h(R(773,824,5),725,747)),("stairs.west.2",h(R(840,886,5),725,747)),("stairs.west.3",h(R(904,950,5),725,747)),("stairs.west.4",v(R(775,816,5),981,1003))],
"east-corridor":[("stairs.east.1",h(R(773,824,5),1301,1323)),("stairs.east.2",h(R(840,886,5),1301,1323)),("stairs.east.3",h(R(904,950,5),1301,1323)),("stairs.east.4",v(R(1228,1274,5),981,1003))],
"stair-corridor":[("stairs.down.1",h([965,970,975],821,843)),("stairs.down.3",v(R(774,820,5),1013,1035)),("stairs.down.4",v(R(716,757,5),1013,1035)),("stairs.down.5",h(R(963,1014,5),693,715))],
"hall":[("stairs.stage.west",v([967,972,977,982],957,989)),("stairs.stage.east",v([1066,1071,1076,1081],957,989)),
("stairs.side.west",h(R(1012,1038,5),904,931)),("stairs.side.east",h(R(1012,1038,5),1117,1144)),
("stairs.walk.west",v(R(950,971,5),1052,1080)),("stairs.walk.east",v(R(1078,1099,5),1052,1080))]}
p="out/decor.svg";s=open(p).read()
css=open("style/tokens.css").read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+"\n"+css+"\n"+m[2],s,flags=re.S)
s=re.sub(r'(<g id="hall" [^>]*>\n).*?(</g>)',r'\1\2',s,flags=re.S)
for g,l in F.items():
    b="".join(f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>\n' for i,d in l)
    s=re.sub(rf'(<g id="{g}" [^>]*>\n)',lambda m:m[1]+b,s)
open(p,"w").write(s)
