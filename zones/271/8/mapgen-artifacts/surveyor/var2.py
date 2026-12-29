import json,subprocess,shutil,re
A=json.load(open('scratch/A.json'))
def ops(f): 
    d=json.loads(json.dumps(A)); f(d['trims'][0]['ops'],d); return d
def cut(o,v): o[0]['above']=v
def D(v,**t):
    def f(o,d):
        del o[2]; cut(o,v)
        if t: d['trims'][0]['tracing']=t
    return ops(f)
V={'D2':D(2),'D25':D(2.5),'D3':D(3),'D25_reach3':D(2.5,reach_yalm=3),'D25_gap6':D(2.5,gap_yalm=6),'D3_reach3_gap6':D(3,reach_yalm=3,gap_yalm=6)}
from PIL import Image,ImageDraw
W=Image.new('RGB',(1500,1300))
for i,(n,d) in enumerate(V.items()):
    json.dump(d,open('out/trim.json','w'),indent=1)
    r=subprocess.run(['./mg','extract','walls','271/8','--preview'],capture_output=True,text=True).stdout
    c=subprocess.run(['./mg','extract','cover','271/8','--no-history'],capture_output=True,text=True).stdout
    print(n,re.search(r'caves: (.*?px)',r)[1],[l[:110] for l in c.splitlines() if l.startswith(('caves |','all reached','passed'))][-3:])
    s=open('views/walls-all.svg').read(); open(f'scratch/w_{n}.svg','w').write(s)
    s=s.replace('width="2048" height="2048" viewBox="0 0 2048 2048"','width="980" height="1250" viewBox="850 820 340 480"').replace('fill="none" stroke="#e020c0"','fill="none" stroke="#000" stroke-width="2"')
    open('scratch/t.svg','w').write(s); subprocess.run(['rsvg-convert','-b','white','-o','scratch/t.png','scratch/t.svg'])
    im=Image.open('scratch/t.png').convert('RGB'); im.thumbnail((500,650)); W.paste(im,((i%3)*500,(i//3)*650)); ImageDraw.Draw(W).text(((i%3)*500+10,(i//3)*650+5),n,fill='red')
W.save('views/var.png'); shutil.copy('scratch/A.json','out/trim.json')
