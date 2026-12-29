import subprocess
NS=[(960,896,'north-corridor'),(960,960,'north-corridor'),(768,960,'northwest-halls'),(1024,960,'northeast-halls'),(1152,960,'northeast-halls'),(768,1216,'southwest-halls'),(896,1216,'southwest-halls'),(1152,1216,'southeast-halls')]
EW=[(832,896,'northwest-halls'),(832,1024,'northwest-halls'),(1088,896,'northeast-halls'),(1088,1152,'southeast-halls'),(832,1280,'southwest-halls'),(1088,1280,'southeast-halls')]
for k,l in (('ns',NS),('ew',EW)):
    for x,y,a in l:
        s=[]
        for i,o in enumerate((-10,-5,0,5,10),1):
            d=f'M{x-7},{y+o} L{x+7},{y+o}' if k=='ns' else f'M{x+o},{y-7} L{x+o},{y+7}'
            s.append(f'<path id="stair-{x}-{y}-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
        r=subprocess.run(['./mgpy','svgq.py','add',a,''.join(s)],capture_output=True,text=True)
        print(r.returncode,(r.stdout+r.stderr).strip()[-200:])
