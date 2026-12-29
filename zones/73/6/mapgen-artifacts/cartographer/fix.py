import re
p='scratch/draw.py'; s=open(p).read()
i=s.index("W('wall-tcb79a'"); j=s.index("b+=g('west")
s=s[:i]+"""W('wall-tcb79a','M928,916 L963,916 L963,867 L1085,867 L1085,916 L1117,916 L1117,940 L1085,940 L1085,980 L1120,980'),
W('wall-td9c95','M1120,1004 L1085,1004 L1085,1053 L1036,1053 L1036,1088'),
W('wall-t48cdf','M1012,1088 L1012,1053 L963,1053 L963,1004 L931,1004 L931,980 L963,980 L963,940 L928,940'))
"""+s[j:]
s=re.sub(r"W\('wall-t04c9e'.*\n","W('wall-t54d32','M928,923 L928,899 L867,899 L867,957 L928,957 L928,933'))\n",s)
s=re.sub(r"W\('wall-t67125'.*\n","W('wall-t9f84a','M1120,987 L1120,963 L1181,963 L1181,1021 L1120,1021 L1120,997'))\n",s)
s=re.sub(r"W\('wall-tc7215'.*\n","W('wall-t0e125','M1019,1088 L995,1088 L995,1149 L1053,1149 L1053,1088 L1029,1088'))\n",s)
s=s.replace("s.index('</defs>')+7","s.index('</defs>')+7")
open(p,'w').write(s)
