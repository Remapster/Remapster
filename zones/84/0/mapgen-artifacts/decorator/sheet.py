import subprocess,glob
from PIL import Image,ImageDraw
C={'c0':(1403,1172),'c1':(1345,1116),'c2':(1350,1054),'c3':(1088,1096),'c4':(1213,880),'c5':(1086,780),'c6':(684,762),'c7':(798,623),'c8':(721,599),'c9':(768,1086),'ca':(1434,1077)}
S=Image.new('RGB',(1600,1200))
for i,(k,(x,y)) in enumerate(C.items()):
    b=(x-20,y-20,x+20,y+20)
    subprocess.run(['./xi','crop','84','0',f'{b[0]},{b[1]}',f'{b[2]},{b[3]}','--zoom','10','--maps','map','--out','scratch/after'],check=True,capture_output=True)
    im=Image.open(f'scratch/after/map-{b[0]}-{b[1]}-{b[2]}-{b[3]}-x10.png').convert('RGB');ImageDraw.Draw(im).text((6,6),k,fill='red')
    S.paste(im,(400*(i%4),400*(i//4)))
S.save('scratch/sheet.png')
