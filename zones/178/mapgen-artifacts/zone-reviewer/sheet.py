from PIL import Image
import glob
f=[g for m in (4,3,5,15,2) for g in sorted(glob.glob(f'maps/{m}/views/view_*.png'))]
print(*f,sep='\n')
W=Image.new('RGB',(4*640,2*480))
for i,g in enumerate(f): W.paste(Image.open(g).convert('RGB').resize((640,480)),(i%4*640,i//4*480))
W.save('scratch/views.png')
