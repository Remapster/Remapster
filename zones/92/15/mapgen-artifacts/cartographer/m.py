from PIL import Image
import glob
fs=sorted(glob.glob('views/view*.png'))
w=Image.new('RGB',(1920,480*((len(fs)+2)//3)))
for i,f in enumerate(fs): print(i,f); w.paste(Image.open(f).convert('RGB').resize((640,480)),(i%3*640,i//3*480))
w.save('scratch/m.png')
