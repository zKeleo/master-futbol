# corre_plata.sh etiqueta index años "Club|PAIS|modo" ...: de a dos
cd /home/claude/master-futbol; T=$1;I=$2;N=$3;shift 3;python3 -m http.server 8765 >/dev/null 2>&1 & P=$!;sleep 1
printf '%s\n' "$@" | xargs -P 2 -d '\n' -I{} bash -c 'IFS="|" read c p m <<<"{}";python3 /home/claude/scripts/mide_plata.py "/home/claude/plata/'$T'-${c// /_}-$m.json" "$c" $p '$N' $m '$I' > "/home/claude/plata/'$T'-${c// /_}-$m.log" 2>&1'; kill $P
