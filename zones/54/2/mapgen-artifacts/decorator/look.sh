./mgpy scratch/fade2.py && ./mg compose 54/2 --preview --role decorator && ./mgpy -c "
from PIL import Image
Image.open('preview/map.png').convert('RGB').resize((1400,1400)).save('scratch/r1.png')"
