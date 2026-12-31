import re
t=open("decor.svg").read()
w=[float(m) for m in re.findall(r'high-hill-\d+"[^>]*?width="([\d.]+)"',t)]
print(len(w),sorted(set(w)))
