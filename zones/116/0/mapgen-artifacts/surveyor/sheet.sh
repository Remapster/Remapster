for t in field stairs; do for b in "230 95 262 127" "318 223 346 251" "296 337 322 363" "215 346 245 376"; do ./mg extract view 116 --trim $t --box $b | grep png; done; done > scratch/v.txt
./mgpy -c "
from PIL import Image
v=open('scratch/v.txt').read().split()
s=Image.new('RGB',(2400,1200))
for i,f in enumerate(v): s.paste(Image.open(f).convert('RGB').resize((600,600)),(i%4*600,i//4*600))
s.save('scratch/b.png')"
