# around each climbing marker and marker on odd ground: heights on a 5x5 grid, 4 m.u. apart
import subprocess,sys,re
M={'climb D-8':(134.3,256),'climb E-6':(153.2,189),'climb G-10':(223.7,320.5),'climb E-12':(166.5,364.2),'climb E-10':(168.7,334),'climb I-11':(295.7,339.5),'climb K-10':(354.2,321.5),'climb L-10':(390.7,339.2),'climb K-8':(360.2,242.2),'climb K-7':(345,212),'climb K-6':(360.5,182.2),'climb G-7':(216.5,212),'homepoint':(246.5,211.5),'zone_to_2':(195.2,360.2),'mining L-7':(374.5,234.5),'mining E-9':(166.7,279.2),'lost J-10':(269.2,296.5)}
pts=[];k=[]
for n,(x,y) in M.items():
  for dy in range(-8,9,4):
    for dx in range(-8,9,4): pts.append((x+dx,y+dy))
r=subprocess.run(['./mg','extract','probe','266/0','--trim','ravine','--r','0.5','--at']+[str(c) for p in pts for c in p],capture_output=True,text=True)
open('scratch/pr.err','w').write(str(r.returncode)+r.stdout[-1500:]+r.stderr[-3000:])
rows=[l for l in r.stdout.splitlines() if ' | ' in l][1:]
i=0
for n in M:
  print(n,M[n])
  for a in range(5):
    out=[]
    for b in range(5):
      c=rows[i].split(' | ');i+=1
      f=re.sub('unreached','U',re.sub('visible','V',re.sub('hidden','X',c[1])))
      t=re.search(r'h (-?[\d.]+)',c[2]); out.append((f[:30]+' /'+(t.group(1) if t else '?')).ljust(38))
    print('  '+'|'.join(out))
