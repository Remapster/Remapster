import json,subprocess,shutil,re
A=json.load(open('scratch/A.json'))
def ops(f): 
    d=json.loads(json.dumps(A)); f(d['trims'][0]['ops'],d); return d
def cut(o,v): o[0]['above']=v
V={'A':ops(lambda o,d:None),
'B_nobox':ops(lambda o,d:o.__delitem__(slice(3,None))),
'C_cut3':ops(lambda o,d:cut(o,3)),
'D_nodrop':ops(lambda o,d:o.__delitem__(2)),
'E_names_none':ops(lambda o,d:(o.__delitem__(1))),
'F_cut2.5':ops(lambda o,d:cut(o,2.5))}
from PIL import Image,ImageDraw
W=Image.new('RGB',(1500,1960))
for i,(n,d) in enumerate(V.items()):
    json.dump(d,open('out/trim.json','w'),indent=1)
    r=subprocess.run(['./mg','extract','walls','271/8','--preview'],capture_output=True,text=True).stdout
    c=subprocess.run(['./mg','extract','cover','271/8','--no-history'],capture_output=True,text=True).stdout
    print(n,re.search(r'caves: (.*?px)',r)[1],[l[:110] for l in c.splitlines() if l.startswith(('caves |','all reached','passed'))][-3:])
    s=open('views/walls-all.svg').read(); open(f'scratch/w_{n}.svg','w').write(s)
    s=s.replace('width="2048" height="2048" viewBox="0 0 2048 2048"','width="980" height="1250" viewBox="850 820 340 480"').replace('fill="none" stroke="#e020c0"','fill="none" stroke="#000" stroke-width="2"')
    open('scratch/t.svg','w').write(s); subprocess.run(['rsvg-convert','-b','white','-o','scratch/t.png','scratch/t.svg'])
    im=Image.open('scratch/t.png').convert('RGB'); im.thumbnail((500,980)); W.paste(im,((i%3)*500,(i//3)*980)); ImageDraw.Draw(W).text(((i%3)*500+10,(i//3)*980+5),n,fill='red')
W.save('views/var.png'); shutil.copy('scratch/A.json','out/trim.json')
