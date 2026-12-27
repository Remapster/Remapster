import subprocess
from PIL import Image
S={'a':[(1,1376,1272,60),(2,992,1208,60)],'b':[(7,1400,865,60),(8,1208,609,60)],'c':[(2,1054,640,60),(6,798,1152,60)],'d':[(4,1052,790,60),(8,988,1290,60)],
'ships1':[(1,1200,1110,70),(2,1104,1170,70),(3,980,910,70),(3,1010,1195,70)],'ships2':[(4,812,1140,70),(4,1040,1255,70),(4,1105,865,70),(5,1210,1045,70)],'ships3':[(6,985,1375,70),(7,775,1310,70),(8,1137,660,70),(8,870,1115,70)],'ships4':[(8,1198,860,70),(8,1080,1220,70),(9,1060,710,70),(9,860,865,70)]}
for k,v in S.items():
    ims=[]
    for m,x,y,r in v:
        maps='map,texture,height,walkable' if len(k)==1 else 'map,texture'
        p=subprocess.run(['./xi','crop','55',str(m),f'{x-r},{y-r}',f'{x+r},{y+r}','--zoom','4','--maps',maps],capture_output=True,text=True)
        f=[l.split('.png')[0]+'.png' for l in p.stdout.splitlines() if 'sheet-' in l]
        if f: ims.append(Image.open(f[0]).convert('RGB'))
        else: print(k,m,p.stdout[-300:],p.stderr[-300:])
    W=max(i.width for i in ims);o=Image.new('RGB',(W,sum(i.height for i in ims)),'white');y=0
    for i in ims:o.paste(i,(0,y));y+=i.height
    o.save(f'scratch/s_{k}.png');print(k,o.size)
