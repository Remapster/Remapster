import subprocess,glob,os,sys
from PIL import Image,ImageDraw
pairs=[(1,(665,960),10,(1241,1088),110),(1,(790,1380),10,(1366,1508),150),(1,(832,1180),10,(1408,1308),120),(1,(1175,1090),4,(983,1026),70),(1,(1152,1184),4,(960,1120),70),(1,(1249,1212),4,(1057,1148),70),(1,(1217,993),4,(1025,929),70),
(10,(505,1320),11,(1273,1128),110),(10,(535,1408),11,(1303,1216),110),(2,(1056,672),6,(864,1152),70),(3,(1060,960),9,(932,1024),70),
(5,(903,991),10,(711,1375),70),(5,(1011,863),10,(819,1247),70),(5,(1152,928),10,(960,1312),70),(5,(1184,1017),10,(992,1401),70),(6,(1184,845),10,(1120,1421),70),
(7,(992,970),11,(1056,1290),70),(7,(1085,1056),11,(1149,1376),70),(8,(1056,1081),11,(736,1081),70),(8,(1056,960),11,(736,960),70),(8,(1152,1056),11,(832,1056),70)]
def crop(m,c,r):
    res=subprocess.run(['./xi','crop','54',str(m),f'{c[0]-r},{c[1]-r}',f'{c[0]+r},{c[1]+r}','--zoom',str(max(2,420//(2*r))),'--maps','map'],capture_output=True,text=True)
    import re
    fs=re.findall(r'(/\S+\.png)',res.stdout)
    if not fs: print(res.stdout,res.stderr);return Image.new('RGB',(420,420))
    return Image.open(fs[0]).convert('RGB').resize((420,420))
W=[]
for a,ca,b,cb,r in pairs:
    im=Image.new('RGB',(850,450),'white');d=ImageDraw.Draw(im)
    for i,(m,c) in enumerate(((a,ca),(b,cb))):
        im.paste(crop(m,c,r),(i*425,28));d.text((i*425+4,8),f'map {m} at {c} r{r}',fill='black')
    W.append(im)
for k in range(0,len(W),8):
    s=Image.new('RGB',(1720,1820),'white')
    for j,im in enumerate(W[k:k+8]): s.paste(im,((j%2)*860,(j//2)*455))
    s.save(f'scratch/pairs{k//8}.png')
