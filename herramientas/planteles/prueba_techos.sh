# prueba_techos.sh nombre veces [G=.. J=..]: arma una copia con el parche y la mide
N=$1;V=$2;shift 2;cp /home/claude/master-futbol/index.html /tmp/t_$N.html;python3 /home/claude/scripts/parche_techos.py /tmp/t_$N.html "$@"&&bash /home/claude/scripts/corre_techos.sh /home/claude/techos/$N $V 30 /tmp/t_$N.html;python3 /home/claude/scripts/ve_techos.py /home/claude/techos/$N
