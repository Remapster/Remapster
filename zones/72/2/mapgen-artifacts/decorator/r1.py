import subprocess
def s(*a):
    r=subprocess.run(['./mgpy','svgq.py','set',*a],capture_output=True,text=True);print(r.stdout.strip()[:160],r.stderr.strip()[:300])
for n in('north','west','east'):
    s(f'basin-{n}','class=rm-f-paper rm-s-decoration'); s(f'basin-{n}-water','class=rm-s-decoration')
for i in range(1,7): s(f'stair-south-{i}','x1=1014','x2=1034')
