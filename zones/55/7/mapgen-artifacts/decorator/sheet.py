from PIL import Image, ImageOps
import glob
ims=[Image.open(glob.glob(f'scratch/{d}/map-*.png')[0]).convert('RGB') for d in 'og']
W=Image.new('RGB',(780*2,1560))
for i,m in enumerate(ims):
    W.paste(m,(780*i,0)); W.paste(ImageOps.autocontrast(m.split()[2],cutoff=(8,1)).convert('RGB'),(780*i,780))
W.save('scratch/sheet3.png')
