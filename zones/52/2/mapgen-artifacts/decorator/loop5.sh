cd .
for i in $(seq $1 $2); do ./mgpy scratch/try5.py $i; ./mg compose 52/2 --preview --role decorator >/dev/null 2>&1; r=$(./mgpy scratch/score4.py); echo "$i $r" >> scratch/tries5.txt; case "$r" in "0 "*) echo found $i; exit 0;; esac; done; echo none
