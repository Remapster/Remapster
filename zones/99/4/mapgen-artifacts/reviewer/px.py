from PIL import Image
for f in('map','original'):
    im=Image.open(f'views/{f}-832-576-1088-960-x3.png').convert('RGB')
    print(f,{p:im.getpixel(((p[0]-832)*3,(p[1]-576)*3)) for p in [(992,620),(992,680),(992,735),(975,705),(950,690),(925,725),(960,800),(992,840),(980,860),(992,895),(992,930),(950,717),(860,860)]})
