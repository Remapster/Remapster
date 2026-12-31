from PIL import Image
import glob
n='w1 w2 n1 n2 s1 e1 s2 e2 st st2'.split()
o=Image.new('RGB',(640*3,480*4))
for i,k in enumerate(n): o.paste(Image.open(f'views/{k}.png').convert('RGB').resize((640,480)),(i%3*640,i//3*480))
o.save('views/m.png')
