from PIL import Image
n=['dome1','dome2','dome3','mach1','mach2','mach2b','mach1b']
s=Image.new('RGB',(2700,1950))
for i,k in enumerate(n): s.paste(Image.open('scratch/'+k+'.png').convert('RGB'),((i%3)*900,(i//3)*650))
s.save('scratch/all.png')
