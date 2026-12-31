from PIL import Image
import glob
im=[Image.open(max(glob.glob('views/%s-tex-80*.png'%t))).convert('RGB') for t in ['upper','arena','lower','bottom']]
w,h=im[0].size
o=Image.new('RGB',(2*w,2*h))
for i,m in enumerate(im): o.paste(m,((i%2)*w,(i//2)*h))
o.save('scratch/four.png')
