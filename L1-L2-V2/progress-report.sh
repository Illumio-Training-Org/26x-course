#!/bin/bash
# How far did people get in ! 26.x L1-L2 V2? Reads the PROGRESS lines each lab
# writes to the Instruqt track log when it shuts down. Run on your Mac.
#   ./progress-report.sh                  every session in the last 24 hours
#   ./progress-report.sh 72h              ... in the last 72 hours
#   ./progress-report.sh 24h <session>    one session (Session ID in Instruqt)
SINCE="${1:-24h}"; SESSION="$2"
OUT="$(mktemp)"; trap 'rm -f "$OUT"' EXIT
case "$SINCE" in *[!0-9h]*|"") echo "give the time in hours, for example 72h"; exit 2 ;; esac
FROM="$(date -u -v-"${SINCE%h}"H +%Y-%m-%dT%H:%M:%SZ)" || exit 2
if [ -n "$SESSION" ]; then set -- --participant-id "$SESSION"; else set -- illumio-training/26x-l1-l2-v2; fi
echo "Reading the Instruqt log since $FROM (up to 3 minutes)..."
instruqt track logs "$@" --since "$FROM" > "$OUT" 2>&1 &
PID=$!
# The command follows the log for ever: stop after 30 s with nothing new.
last=-1; quiet=0
for _ in $(seq 36); do
  sleep 5; kill -0 $PID 2>/dev/null || break
  n=$(wc -l < "$OUT"); if [ "$n" = "$last" ]; then quiet=$((quiet+1)); else quiet=0; last=$n; fi
  [ $quiet -ge 6 ] && break
done
[ $quiet -ge 6 ] || echo "(stopped while log lines were still arriving: the list may be incomplete)"
kill $PID 2>/dev/null; wait $PID 2>/dev/null
grep -a 'PROGRESS: ' "$OUT" | awk '{id=$2; t=$1; sub(/.*PROGRESS: /,""); if(id!=last){print "\nSession " id "  (ended " t ")"; last=id} print "  " $0}' | grep . \
  || { echo "No PROGRESS lines found."; grep -aiE '^.{0,3}error' "$OUT" | head -3; }
