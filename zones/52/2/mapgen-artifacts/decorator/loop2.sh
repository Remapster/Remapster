cd .
for i in $(seq 0 80); do
 ./mgpy scratch/try2.py $i; ./mg compose 52/2 --preview --role decorator >/dev/null 2>&1
 r=$(./mgpy scratch/score2.py); echo "$i $r" >> scratch/tries2.txt
 case "$r" in "0 "*) exit 0;; esac
done
