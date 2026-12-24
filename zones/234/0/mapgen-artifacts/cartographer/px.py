from PIL import Image
im=Image.open('preview/map.png').convert('RGB');print(im.size);s=im.size[0]/2048
for n,p in dict(square=(930,1060),walk=(1072,850),trench=(1200,850),trench2=(1330,935),trench_w=(1094,850),northlane=(755,620),mid=(760,700),dep=(910,1050),auction=(1090,1000),lane=(742,1070),gate=(1040,1200)).items(): print(n,im.getpixel((int(p[0]*s),int(p[1]*s))))
