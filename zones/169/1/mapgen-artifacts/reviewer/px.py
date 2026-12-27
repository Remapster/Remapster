from PIL import Image
import glob
f=[g for g in glob.glob('scratch/map-*x2.png')][0]; print(f)
im=Image.open(f).convert('RGB')
x0,y0=[int(v) for v in f.split('map-')[1].split('-')[:2]]
pts={'north way -8':(736,630),'landing':(765,672),'corridor -16':(860,700),'canal bed H6 -21':(992,770),'canal bed H7':(1030,864),'walkway H7':(1030,856),'ring wide walk':(988,864),'chamber F8 -25':(800,992),'way z4p4 -24':(864,970),'tunnel -22':(960,992),'chamber I8 -22':(1042,1056),'chamber E9 -22':(658,1120),'bed to hall':(705,1120),'hall ring -12':(729,1080),'hall N basin -16.5':(745,1072),'hall mid basin -18':(745,1100),'hall canal -22':(750,1120),'hall canal b':(740,1120),'cross walk -14':(743,1088),'K passage -21':(1335,928),'west canal bed':(960,1120),'SE':(1230,1120),'J8 round':(1312,992),'mid walkway':(768,1120)}
for k,(x,y) in pts.items(): print(k,(x,y),im.getpixel(((x-x0)*2,(y-y0)*2)))
