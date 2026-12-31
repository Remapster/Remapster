from PIL import Image
w=Image.new('RGB',(1536,384))
for i in (1,2,3): w.paste(Image.open(f'scratch/c{i}.webp').convert('RGB').resize((512,384)),((i-1)*512,0))
w.save('scratch/c.png')
