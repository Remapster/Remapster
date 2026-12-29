import pickle
from PIL import Image,ImageDraw
Q,k=pickle.load(open('scratch/cov.pkl','rb'))
im=Image.new('RGB',(1740,2000),'white');d=ImageDraw.Draw(im)
f=lambda c:[((x-690)*2,(y-560)*2) for x,y in c]
for p,kk in sorted(zip(Q,k),key=lambda t:-t[0].area):
    if kk==0 and p.area>1e5: continue
    d.polygon(f(p.exterior.coords),fill=['#eee','#9bc','#dc8','#fd9'][kk],outline='black')
    
im.save('views/cov.png')
