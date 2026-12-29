v(){ ./mg view 66/2 0 --filter dark --size 800x600 --out views/$1.png "${@:2}" 2>&1 | grep -iE 'error|no walk'; }
v a --at 780,960 --yaw 270 --pitch 5 --height 4
v b --at 790,1010 --yaw 0 --pitch 0 --height 3
v c --at 800,1000 --yaw 170 --pitch 0 --height 3
./mgpy -c "
from PIL import Image
o=Image.new('RGB',(2400,600))
for i,c in enumerate('abc'):o.paste(Image.open(f'views/{c}.png').convert('RGB'),(i*800,0))
o.save('views/sheet3.png')"
