while read -r a b z; do ./xi crop 88 0 $a $b --zoom $z --maps ${M:-texture-overlay:land walkable:land height-overlay:land gamemap} </dev/null 2>&1 | grep -E 'sheet|rror'; done
