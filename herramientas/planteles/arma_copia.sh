# arma_copia.sh salida parche...: el index de ahora más esos parches, en una copia
O=$1;shift;cp /home/claude/master-futbol/index.html $O;for p in "$@";do python3 /home/claude/scripts/$p $O||exit 1;done
