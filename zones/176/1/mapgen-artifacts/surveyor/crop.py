from PIL import Image
import glob
fs=sorted(glob.glob('views/try-*.png'))+['views/walls-all-caves.png']
out=Image.new('RGB',(3*520,2*560),'white')
for i,f in enumerate(fs):
    print(i,f)
    im=Image.open(f).convert('RGB').crop((690,870,870,1070)).resize((510,550))
    out.paste(im,((i%3)*520,(i//3)*560))
out.save('views/tries.png')
