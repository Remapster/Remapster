from PIL import Image
import glob
P=[(868,1070),(977,1015),(1057,1010),(1016,1085),(1022,1200),(1166,1020),(1182,1073)]
m=Image.new('RGB',(2000,1000))
for i,(x,y) in enumerate(P):
    m.paste(Image.open(f'views/view_{x}_{y}_yaw0_pitch15_low.png').convert('RGB').resize((500,500)),(i%4*500,i//4*500))
m.save('scratch/mont.png')
