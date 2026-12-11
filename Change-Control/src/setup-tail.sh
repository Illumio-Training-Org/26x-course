APPEOF
chmod 700 /usr/local/bin/change-control
nohup python3 /usr/local/bin/change-control > /var/log/change-control.log 2>&1 < /dev/null &
for i in $(seq 20); do curl -s -o /dev/null http://localhost:8080/ && { echo "CHECK-OK: change-control-page"; exit 0; }; sleep 1; done
echo "CHECK-FAIL: change-control-page (see /var/log/change-control.log)"
