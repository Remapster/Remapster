import subprocess
from PIL import Image, ImageDraw
P=[(1386,998),(1220,1042),(695,888),(696,983),(699,1050),(808,1129),(808,1159),(776,1194),(1315,974),(1400,1000),(1429,1160),(1234,1219),(1323,1224),(1225,1255),(754,956),(1303,967)]
S=Image.new('RGB',(4*330,4*330),'white')
for i,(x,y) in enumerate(P):
    o=subprocess.run(['./xi','crop','215','0',f'{x-20},{y-20}',f'{x+20},{y+20}','--zoom','8','--maps','map'],capture_output=True,text=True).stdout
    f=[l.split('.png')[0]+'.png' for l in o.splitlines() if '.png' in l][-1].strip()
    im=Image.open(f).convert('RGB'); ImageDraw.Draw(im).text((4,4),f'{x},{y}',fill='red'); S.paste(im,(i%4*330,i//4*330))
S.save('scratch/gas.png')
