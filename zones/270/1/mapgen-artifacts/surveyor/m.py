from PIL import Image
n=["116-76-56","121-405-50","430-120-30","290-212-30"]
im=Image.new('RGB',(1500,1500))
for i,k in enumerate(n):
    a=Image.open(f'views/caves-tex-{k}-filter-dark.png').convert('RGB').resize((750,750)); im.paste(a,((i%2)*750,(i//2)*750))
im.save('scratch/four.png')
