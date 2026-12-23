import itertools
pts=[]
u=205
while u<337:
  v=188
  while v<304:
    pts+=[u,v]; v+=2.5
  u+=2.5
print(*pts)
