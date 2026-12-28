from PIL import Image
import glob
fs=['views/ground-tex-215-250-110-filter-gamma2.png','views/tunnels-tex-215-250-110-filter-gamma2.png','views/ground-tex-150-135-90-filter-gamma2.png','views/tunnels-tex-150-135-90-filter-gamma2.png']
ims=[Image.open(f).convert('RGB').resize((1000,1000)) for f in fs]
S=Image.new('RGB',(2000,2000))
for i,im in enumerate(ims):S.paste(im,((i%2)*1000,(i//2)*1000))
S.save('views/four.png')
