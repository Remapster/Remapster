import subprocess
from PIL import Image
S={'a':[(1,1376,1272,70),(2,992,1208,70),(7,1400,865,70),(8,1208,609,70)],'b':[(6,798,1150,70),(2,1050,640,70),(8,988,1285,70),(4,1052,790,70)],
'c':[(1,1056,645,80),(2,991,581,80),(4,992,836,80),(6,1212,992,80),(6,584,992,80),(9,1339,736,80),(9,1213,992,80)],
'd':[(1,1200,1110,70),(2,1104,1170,70),(3,980,910,70),(3,1010,1195,70),(6,985,1375,70)],'e':[(8,1137,660,70),(8,870,1115,70),(8,1198,860,70),(8,1080,1220,70),(4,1105,865,70),(9,1060,710,70)]}
for k,v in S.items():
    ims=[]
    for m,x,y,r in v:
        p=subprocess.run(['./xi','crop','55',str(m),f'{x-r},{y-r}',f'{x+r},{y+r}','--zoom','5','--maps','map','--ruler'],capture_output=True,text=True)
        f=[l.split('.png')[0]+'.png' for l in p.stdout.splitlines() if '.png' in l]
        ims.append(Image.open(f[-1]).convert('RGB').resize((800,800)))
    o=Image.new('RGB',(1610,810*((len(ims)+1)//2)),'white')
    for i,a in enumerate(ims):o.paste(a,((i%2)*810,(i//2)*810))
    o.save(f'scratch/r1_{k}.png')
ims=[]
for m in (1,2,3,4,6,7,8,9):
    p=subprocess.run(['./xi','crop','55',str(m),'500,560','1500,1560','--zoom','1','--maps','map'],capture_output=True,text=True)
    f=[l.split('.png')[0]+'.png' for l in p.stdout.splitlines() if '.png' in l]
    ims.append(Image.open(f[-1]).convert('RGB'))
for j in (0,4):
    o=Image.new('RGB',(2010,2010),'white')
    for i,a in enumerate(ims[j:j+4]):o.paste(a,((i%2)*1010,(i//2)*1010))
    o.save(f'scratch/r1_w{j}.png')
