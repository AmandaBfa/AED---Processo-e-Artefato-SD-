#!/bin/bash
cat > /usr/local/bin/date <<'SH'
#!/bin/bash
if [ "$1" = "+%s%3N" ]; then python3 -c 'import time;print(int(time.time()*1000))'; else exec /usr/bin/date "$@"; fi
SH
chmod +x /usr/local/bin/date; date +%s%3N; /usr/bin/date --version | head -1
