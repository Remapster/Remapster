import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/h.py').read())
h,_=H(8);print('8 E')
for y in range(960,1012,4): print(y,' '.join('%5.1f'%h[2*y,2*x] for x in range(1066,1038,-2)))
h,_=H(1);print('1 E')
for y in range(1024,1076,4): print(y,' '.join('%5.1f'%h[2*y,2*x] for x in range(938,910,-2)))
print('1 S');
for x in range(836,896,4): print(x,' '.join('%5.1f'%h[2*y,2*x] for y in range(1124,1096,-2)))
h,_=H(12);print('12 S')
for x in range(976,1024,4): print(x,' '.join('%5.1f'%h[2*y,2*x] for y in range(1066,1040,-2)))
h,_=H(10);print('10 S')
for x in range(1032,1092,4): print(x,' '.join('%5.1f'%h[2*y,2*x] for y in range(1066,1040,-2)))
