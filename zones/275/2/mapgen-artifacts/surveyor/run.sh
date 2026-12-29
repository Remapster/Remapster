./mg trim 275/2 validate
./mg extract cover 275/2 > scratch/c.txt; sed -n '1,60p' scratch/c.txt
for k in cover tex; do ./mg extract view 275/2 --trim halls --kind $k --box 173 172 339 338 --px 1400 >/dev/null; done
