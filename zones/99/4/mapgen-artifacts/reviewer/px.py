from PIL import Image
import glob
for n in ('map','original'):
    f=glob.glob(f'views/{n}-900-640-1084-890-x4.png')[0]; im=Image.open(f).convert('RGB')
    print(n,{p:im.getpixel(((p[0]-900)*4,(p[1]-640)*4)) for p in [(950,690),(975,705),(1034,690),(1009,705),(940,790),(970,830),(992,830),(992,735),(1020,860)]})
