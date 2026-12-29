s=open('scratch/draw.py').read()
s=s.replace("n=1\nfor k,p in W:","""n=1
g=lambda a,b:j(*[k for k,_ in W][a:b])
M=[('wall-tf3755',g(0,9)),('wall-t48213',g(9,10)),('wall-t6a56a',g(10,17))]
for k,p in M:""")
s=s.replace("[(882,876),(876,865),(871,867),(871,876),(877,880)]","[(883,876),(880,870),(876,866),(871,867),(870,872),(872,877),(877,880)]")
open('scratch/draw.py','w').write(s)
