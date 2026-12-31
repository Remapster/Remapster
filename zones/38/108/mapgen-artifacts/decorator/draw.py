import subprocess
rows={768:[696,792,888,1176,1272,1368],864:[696,792,1272,1368],992:[696,1368],1088:[696,792,888,1176,1272,1368],1184:[696,792,888,984,1080,1176,1272,1368],1280:[984,1080],1376:[984,1080],1472:[984,1080]}
P=[(x,y) for y,xs in rows.items() for x in xs]; assert len(P)==32
x=''.join(f'<rect id="pillar-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{a-5}" y="{b-5}" width="10" height="10"/>\n' for i,(a,b) in enumerate(P,1))
subprocess.run(['./mgpy','svgq.py','add','island',x],check=True)
