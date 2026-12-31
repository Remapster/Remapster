import subprocess,sys
def add(area,*x):
    for s in x:
        r=subprocess.run(['./mgpy','svgq.py','add',area,s],capture_output=True,text=True)
        if r.returncode: print(area,s,r.stdout,r.stderr)
def st(i,x1,y1,x2,y2): return f'<line id="{i}" data-layer="stairs" class="rm-s-stair" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
add('west-corridor',*[st(f'stair-north-{k+1}',885,1092+5*k,907,1092+5*k) for k in range(10)])
add('west-corridor',*[st(f'stair-west-{k+1}',913+5*k,1141,913+5*k,1163) for k in range(8)])
add('exit-chamber',*[st(f'stair-platform-{k+1}',1133+4*k,1148,1133+4*k,1156) for k in range(3)])
add('north-hall',*[st(f'stair-hall-{k+1}',1017,713+4*k,1031,713+4*k) for k in range(3)])
add('great-hall',
 '<circle id="step-ring-outer" data-layer="stairs" class="rm-s-stair" cx="1024" cy="1024" r="41"/>',
 '<path id="step-ring-inner" data-layer="stairs" class="rm-s-stair" d="M1017,995 A30,30 0 1 0 1031,995 L1031,1005 A20,20 0 1 1 1017,1005 Z"/>',
 '<circle id="lift-plate" data-layer="landmarks" class="rm-s-building" cx="1024" cy="1024" r="12" fill="none"/>')
P='<circle id="{}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{}" cy="{}" r="3"/>'
add('great-hall',*[P.format(f'lift-pillar-{k+1}',x,y) for k,(x,y) in enumerate([(1012,1012),(1036,1012),(1012,1036),(1036,1036)])])
add('north-hall',*[P.format(f'hall-pillar-{k+1}',x,y) for k,(x,y) in enumerate([(1001,729),(1046,729),(1001,755),(1046,755)])])
add('north-hall',*[f'<line id="dome-rib-{k+1}" data-layer="landmarks" class="rm-s-decoration" x1="{a}" y1="{b}" x2="{c}" y2="{d}"/>' for k,(a,b,c,d) in enumerate([(1015,747,1009,751),(1024,753,1024,759),(1033,747,1039,751)])])
for k,p in enumerate(['887,1025 892,1014 897,1017 892,1028','899,1014 906,1021 903,1025 896,1019','886,1035 897,1023 900,1027 889,1038','897,1036 899,1029 906,1028 906,1033','896,1037 906,1039 905,1043 895,1041']):
    add('west-corridor',f'<polygon id="fallen-stone-{k+1}" data-layer="decorations" class="rm-f-paper rm-s-decoration" points="{p}"/>')
