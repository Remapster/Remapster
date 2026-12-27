from PIL import Image
import subprocess,re
P=[(992,576),(864,832),(1248,1536),(544,832),(928,960),(480,1024),(608,1408),(928,1216),(864,1728),(864,1472),(1120,1408),(800,383),(608,1088),(1056,1600),(1632,704),(1312,1216),(1088,800),(1344,544),(512,1248),(480,1088)]
S=Image.new('RGB',(5*250,4*250))
for i,(x,y) in enumerate(P):
    o=subprocess.run(['./xi','crop','18','0',f'{x-20},{y-20}',f'{x+20},{y+20}','--zoom','6','--maps','texture'],capture_output=True,text=True).stdout
    S.paste(Image.open(re.search(r'(/\S+\.png)',o)[1]).convert('RGB'),(i%5*250,i//5*250))
S.save('scratch/m.png')
