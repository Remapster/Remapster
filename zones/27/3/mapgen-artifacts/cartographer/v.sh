v(){ o=$1; shift; ./mg view 27 3 "$@" --size 900x650 --out views/a/$o.png 2>&1 | grep 'floors here'; }
