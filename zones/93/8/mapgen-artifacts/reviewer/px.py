from PIL import Image
import glob
im=Image.open(glob.glob('views/plain2/*.png')[0]).convert('RGB')
for n,x,y in [('terrace',1060,984),('terrace',1059,988),('terrace',1061,992),('terrace',1061,980),('hall',1048,984),('hall',1048,965),('hall',1046,1008),('outside',1072,984),('pillar inside',1038,978)]:
    print(n,x,y,'#%02x%02x%02x'%im.getpixel((int((x-1036)*16),int((y-960)*16))))
