back=lambda s:' '.join(reversed(s.split()))
N=len(outer.split()); M=len(rim.split())
for a,b,c,m in (('wall-tc1bc6','wall-tfb98f','wall-tc2fe0',lambda s:s),('wall-t792f4','wall-t84381','wall-t501fa',mir)):
    o=smooth(m(outer),3,N-4)
    add('hall-ring','floor-L0',fl(),F,o+' L'+P(m(back(inner)))[1:]+' Z')
    wall('hall-ring',a,o,U); wall('hall-ring',b,smooth(m(rim),2,M-3),U); wall('hall-ring',c,m(inner),U)
