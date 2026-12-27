for b in "1 708,650 750,684 12" "2 850,1258 900,1292 12" "3 636,1552 684,1588 12" "4 732,1705 774,1738 12" "5 745,600 875,712 6"; do set -- $b; ./xi crop 89 0 $2 $3 --zoom $4 --maps map --out scratch/w$1 >/dev/null 2>&1; done
./mgpy -c "
from PIL import Image;import glob
im=Image.new('RGB',(1950,1000),'white')
for i,(x,y) in enumerate([(0,0),(620,0),(0,450),(620,450),(1240,0)],1):
    im.paste(Image.open(glob.glob(f'scratch/w{i}/map*.png')[0]).convert('RGB'),(x,y))
im.save('scratch/w.png')"
