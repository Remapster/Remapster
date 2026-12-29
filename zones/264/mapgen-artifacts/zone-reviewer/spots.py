import subprocess,glob
from PIL import Image,ImageDraw
spots=[(8,1120,1344,'_7b2'),(3,1204,924,'_7b0'),(3,884,1180,'_7b3'),(9,908,1168,'_7b1'),(2,965,1175,'end'),(6,1080,840,'end'),(11,1235,1050,'end'),(6,960,1055,'roots'),(4,1200,950,'ring'),(2,903,994,'trunk'),(8,983,1228,'trunk'),(9,966,920,'trunk')]
S=Image.new('RGB',(4*400,3*420),'white');d=ImageDraw.Draw(S)
for n,(m,x,y,t) in enumerate(spots):
    X,Y=n%4*400,n//4*420
    im=Image.open(glob.glob(f'maps/{m}/views/map-576-576-1472-1472-x2.png')[0]).convert('RGB')
    c=im.crop(((x-576)*2-95,(y-576)*2-95,(x-576)*2+95,(y-576)*2+95)).resize((390,390))
    S.paste(c,(X,Y+18)); d.text((X,Y+3),f'264/{m} {x},{y} {t}',fill='red')
S.save('scratch/spots.png')
