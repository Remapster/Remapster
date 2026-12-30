import sys;sys.path.insert(0,'scratch')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/tor.py').read())
from PIL import ImageDraw
def grid(x0,y0,x1,y1,st=2):
    print(f'--- ({x0},{y0})-({x1},{y1})  suffix .=floor g=ground r=rock |=line')
    print('        '+' '.join(f'{u(c):7.2f}' for c in range(int((x0-U0)*4),int((x1-U0)*4),st)))
    for r in range(int((y0-V0)*4),int((y1-V0)*4),st):
        o=[]
        for c in range(int((x0-U0)*4),int((x1-U0)*4),st):
            t='|' if Cd[r,c]>.3 else '.' if Fd[r,c]>.5 else 'r' if Rd[r,c]>.5 else 'g' if Gd[r,c]>.5 else ' '
            o.append(f'{top[r,c]:6.1f}{t}')
        print(f'{v(r):7.2f} '+' '.join(o))
grid(1262,1168,1274,1174)
