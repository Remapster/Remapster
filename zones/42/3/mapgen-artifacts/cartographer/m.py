from PIL import Image
o=Image.new('RGB',(1536,768))
for i,n in enumerate(['n','nb','s1','s2','s3']):
    o.paste(Image.open(f'views/{n}.png').convert('RGB').resize((512,384)),(i%3*512,i//3*384))
o.save('views/m.png')
