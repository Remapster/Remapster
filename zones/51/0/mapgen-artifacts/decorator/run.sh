./mgpy scratch/base.py && ./mgpy scratch/bush.py && ./mgpy svgq.py labels | head -1; ./mgpy svgq.py leaders | head -1; ./mgpy svgq.py banner; ./mgpy svgq.py decor-check | head -20; ./mg compose 51 --preview --role decorator | tail -2; ./mgpy -c "
from PIL import Image
im=Image.open('preview/map.png').convert('RGB');im.crop((600,900,3500,3750)).resize((1800,1769)).save('views/p.png')"
