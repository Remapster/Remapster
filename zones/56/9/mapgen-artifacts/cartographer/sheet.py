# steps of all six ramp chambers on one sheet
import subprocess,re
from PIL import Image
boxes=[(765,895,835,965),(965,1025,1035,1095),(1088,1025,1158,1095),(1145,1150,1215,1220),(1280,1020,1350,1090),(885,1205,955,1275)]
ims=[]
for b in boxes:
    out=subprocess.run(['./xi','crop','56','9',f'{b[0]},{b[1]}',f'{b[2]},{b[3]}','--zoom','6','--maps','steps:caves,height:caves','--ids','traced'],capture_output=True,text=True).stdout
    ims.append(Image.open(re.findall(r'(/\S+sheet\S+\.png)',out)[-1]))
W=max(i.width for i in ims);H=max(i.height for i in ims)
s=Image.new('RGB',(W*2,H*3))
for k,i in enumerate(ims): s.paste(i,((k%2)*W,(k//2)*H))
s.save('scratch/ramps.png');print(s.size)
