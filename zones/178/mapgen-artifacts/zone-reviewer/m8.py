from PIL import Image
W=Image.new('RGB',(3*600,2*450))
for i in range(6): W.paste(Image.open(f'scratch/e{i+1}.png').convert('RGB').resize((600,450)),(i%3*600,i//3*450))
W.save('scratch/ends.png')
