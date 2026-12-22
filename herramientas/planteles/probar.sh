cd /home/claude/master-futbol; python3 -m http.server 8765 >/dev/null 2>&1 & P=$!; sleep 1; python3 /home/claude/scripts/$@; kill $P
