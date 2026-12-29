from PIL import Image
o=Image.new('RGB',(1600,1800))
for i,n in enumerate(['m1','m2','m3','m4','m5','m6']):
    o.paste(Image.open(f'views/{n}.png').convert('RGB'),((i%2)*800,(i//2)*600))
o.save('scratch/m.png')
