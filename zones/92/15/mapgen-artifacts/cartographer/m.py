from PIL import Image
fs=[l.strip() for l in open('scratch/v.txt') if l.strip().endswith('png')]
w=Image.new('RGB',(1920,480*((len(fs)+2)//3)))
for i,f in enumerate(fs): w.paste(Image.open(f).convert('RGB').resize((640,480)),(i%3*640,i//3*480))
w.save('scratch/m.png')
