s=open('scratch/build.py').read()
a=s.index('drops=['); b=s.index("s=open('decor.svg')")
s=s[:a]+"""drops=[('west-maze','one-way-w1',634,927,180),('west-maze','one-way-w2',701,929,0),('west-maze','one-way-w3',571,996,90),
('west-maze','one-way-w4',698,993,90),('west-maze','one-way-w5',633,1058,180),('west-maze','one-way-w6',703,1056,0),
('north-ways','one-way-n1',1018,739,90),('north-ways','one-way-n2',1143,674,180)]
"""+s[b:]
s=s.replace("else 1.0","else 0.9").replace("open('labels.json')","open('scratch/labels.base.json')")
open('scratch/build.py','w').write(s)
