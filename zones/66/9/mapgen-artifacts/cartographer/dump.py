import subprocess,re
for l in (3.6,0.6,-1.6):
    t=subprocess.run(['./mgpy','measure.py','contour','846','836','1210','1084','--trim','grounds',f'--level={l}'],capture_output=True,text=True).stdout
    for d in re.findall(r'^\s+d="([^"]+)"',t,re.M):
        for s in re.split(r'(?=M)',d)[2:]: print(l,s)
