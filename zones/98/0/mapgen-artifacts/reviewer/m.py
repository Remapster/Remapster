from PIL import Image
import glob
fs=[sorted(glob.glob(f'scratch/g/{i}/sheet*.png'))[0] for i in range(6)]
W=Image.new('RGB',(1160*2,650*3))
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB'),((i%2)*1160,(i//2)*650))
W.save('scratch/gm.png')
W=Image.new('RGB',(640*3,960))
for i in range(6): W.paste(Image.open(f'scratch/g/v{i}.png').convert('RGB'),((i%3)*640,(i//3)*480))
W.save('scratch/gv.png')
