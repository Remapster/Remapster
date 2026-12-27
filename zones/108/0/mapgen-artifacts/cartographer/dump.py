import re,sys
s=open('walls.svg').read()
want=set(sys.argv[1:])
for m in re.finditer(r'<path id="wall-t(\w+)"[^>]*?data-trace="(\w+)"[^>]*? d="([^"]+)"',s):
    i,t,d=m.groups()
    if i in want: print(i,t,d,'\n')
