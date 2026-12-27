from PIL import Image
import glob
fs=sorted([g for k in ('1112_960','824_985','1130_1075','985_1185') for g in glob.glob('views/view_'+k+'*.png')]);ims=[Image.open(f).convert('RGB').resize((800,600)) for f in fs]
W=Image.new('RGB',(1600,600*((len(ims)+1)//2)))
for i,m in enumerate(ims): W.paste(m,(i%2*800,i//2*600))
W.save('scratch/m.png');print(fs)
