import subprocess,sys
def add(area,xml):
    r=subprocess.run([sys.executable,'svgq.py','add',area,xml],capture_output=True,text=True)
    if r.returncode: print(xml,r.stdout,r.stderr)
def flight(area,name,vals,a,b,horizontal):
    for i,v in enumerate(vals,1):
        d=f'M{a},{v} L{b},{v}' if horizontal else f'M{v},{a} L{v},{b}'
        add(area,f'<path id="stair-{name}-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
flight('west-corridor','west-north',[967,972,977,982,986],666,678,True)
flight('west-corridor','west-east',[679,684,689,694,698],986,998,False)
flight('west-corridor','to-cave',[846,851,856,861,866,871,876,881],986,998,False)
flight('east-corridor','cave-door',[967,972,977,981,985],1050,1062,True)
flight('east-corridor','cave-door-east',[1064,1068,1072,1076,1081],986,998,False)
flight('east-corridor','hall-south',[935,940,944,949,953],1114,1126,True)
flight('east-corridor','hall-east',[1129,1133,1137,1141,1145],922,934,False)
add('upper-hall','<circle id="furnace" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1184" cy="858" r="4"/>')
add('cave','<path id="hut-stage-edge" data-layer="decorations" class="rm-s-decoration" d="M1001,890 L995,881 L1006,870 L1011,872"/>')
add('cave','<path id="hut-shelf" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M1006,876 L1008,878 L1001,885 L999,883 Z"/>')
add('cave','<path id="hut-crates" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M1012,886 L1014,889 L1009,893 L1006,891 Z"/>')
add('cave','<path id="south-crates" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M979,1071 L988,1078 L985,1082 L976,1074 Z"/>')
