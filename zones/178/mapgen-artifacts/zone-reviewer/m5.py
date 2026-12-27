from PIL import Image
W=Image.new('RGB',(3*800,2*600))
for i,n in enumerate(('h2','h2w','r15b','h1','h1e','r1b')): W.paste(Image.open(f'scratch/{n}.png').convert('RGB').resize((800,600)),(i%3*800,i//3*600))
W.save('scratch/halls.png')
