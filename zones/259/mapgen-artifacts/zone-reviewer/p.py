import re
for i in range(1,16):
    for f in ('walls','drawing'):
        s=open(f'maps/{i}/{f}.svg').read(); r=[]
        for d in re.findall(r'\sd="([^"]*)"',s):
            for sub in re.split(r'(?=M)',d):
                n=[float(a) for a in re.findall(r'-?\d+\.?\d*',sub)]
                if len(n)<8 or 'H' in sub or 'V' in sub: continue
                X,Y=n[0::2],n[1::2]
                w,h=max(X)-min(X),max(Y)-min(Y)
                if 10<w<24 and 10<h<24 and 'Z' in sub: r.append((round(min(X)),round(min(Y)),round(w),round(h)))
        print(i,f,len(r),r[:24])
