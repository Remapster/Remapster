./mgpy scratch/make.py | tail -n +2 && ./mg compose 215/0 --preview --role decorator
for b in "1244,1018 1316,1100" "1314,1018 1388,1100" "1244,1098 1316,1186" "1314,1098 1388,1186"; do ./xi crop 215 0 ${b} --zoom 14 --maps map >/dev/null; done
