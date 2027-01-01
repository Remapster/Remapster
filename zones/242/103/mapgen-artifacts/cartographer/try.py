# args: name angle_end_inner angle_end_outer covW covE mouth(deg)
import math,re,subprocess,sys,glob
from PIL import Image
def q(r,a,s): return "%d,%d"%(round(1024+s*r*math.sin(math.radians(a))),round(1228+r*math.cos(math.radians(a))))
base=open('out/drawing.svg').read()
def shape(ring,outer,cov):
    return 'd="M'+' L'.join(ring+outer)+' Z"'+(f' data-covered="{cov}"' if cov else '')
import shutil
for f in glob.glob('views/v[0-9]*'): shutil.rmtree(f)
V=eval(open('scratch/variants.py').read())
tiles=[]
for k,(w,e,*x) in enumerate(V):
    t=base
    for old,new in (x[0] if x else []):
        assert old in t,old
        t=t.replace(old,new,1)
    for i,p in (('floor-2',w),('floor-3',e)):
        t=re.sub(r'(<path id="%s"[^>]*?) d="[^"]*"[^>]*/>'%i,lambda m:m[1]+' '+p+'/>',t)
    open('out/drawing.svg','w').write(t)
    subprocess.run(['./mg','compose','242/103','--preview'],capture_output=True)
    for n,b in (('w',(660,1430,860,1610)),('e',(1170,1430,1370,1610))):
        subprocess.run(['./xi','crop','242','103',*map(str,b),'--zoom','3','--maps','map','--out',f'views/v{k}{n}'],capture_output=True)
        tiles.append((k,n,Image.open(glob.glob(f'views/v{k}{n}/*.png')[0]).convert('RGB')))
open('out/drawing.svg','w').write(base)
W=len(V); o=Image.new('RGB',(600*W,1080))
for k,n,m in tiles: o.paste(m,(600*k,0 if n=='w' else 540))
o.save('views/try.png')
