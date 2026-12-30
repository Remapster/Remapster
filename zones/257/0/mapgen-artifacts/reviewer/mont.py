from PIL import Image
m=Image.new('RGB',(256*4+30,256*3+20))
for i in range(12):
    m.paste(Image.open(__import__('glob').glob(f'scratch/k{i}.png/*.png')[0]).convert('RGB'),((i%4)*266,(i//4)*266))
m.save('scratch/mont.png')
