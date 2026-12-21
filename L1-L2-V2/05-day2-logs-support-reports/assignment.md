---
slug: day2-logs-support-reports
id: acwf2gg6emwk
type: challenge
title: Day 2 - Logs & Support Reports
teaser: Use VEN logs and support reports to find the cause of DNS, port 443, certificate
  and stopped-VEN faults
tabs:
- id: y24to2n8mbp6
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: hgjr0akwcxr7
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: k9git63gm37k
  title: win-01
  type: terminal
  hostname: win-01
- id: ybyiqtjtnisc
  title: CloudCLI
  type: terminal
  hostname: cloud-client
  cmd: bash
difficulty: ""
timelimit: 0
enhanced_loading: null
---
📗 Logs & Support Reports
==========

**How the tickets work.** `scenario start <name>` breaks something; `scenario check <name>` tells you if it's fixed. Use the **Clues** first, the **Walkthrough** if you're stuck. Write each ticket up with **CASE** in your notes.

**If a tab stops responding**, reach the server from **CloudCLI**: `ssh lnx-01`, or `ssh instruqt@win-01` (type `yes` the first time; `exit` to leave).

---

**1) Warm-up: logs and a support report (nothing is broken)**

In the **lnx-01** tab.

**a) Search the logs for errors and warnings:**

```run
grep -E "ERROR|WARN" /opt/illumio_ven_data/log/platform.log | tail -10
grep -E "ERROR|WARN" /opt/illumio_ven_data/log/agentmgr.log | tail -10
```

These are from a **healthy** VEN: background noise. Look for errors that start when a problem starts.

**b) Generate a support report:**

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

**c) See what's inside** (if it says *No such file*, wait a minute):

```run
tar -tzf /opt/illumio_ven_data/reports/illumio-agent-report.tgz | cut -d/ -f2 | sort -u
```

**d) Read one file**, the routing table when the report was made:

```run
tar -xzOf /opt/illumio_ven_data/reports/illumio-agent-report.tgz --wildcards '*/system/route'
```

**e) In the Console:** **Settings → Troubleshoot → VEN Support Bundles**. Note the report's time.

---

**2) Exercise: DNS failure (win-01)**

In the **win-01** tab.

```run
$P = "partner100.illum.io"
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**Break it:** point the PCE name at a wrong address.

```run
$h = "$env:SystemRoot\System32\drivers\etc\hosts"
Add-Content -Path $h -Value "`r`n192.0.2.10`t$P" -Encoding ascii
Clear-DnsClientCache
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**RemoteAddress 192.0.2.10**, **TcpTestSucceeded False**. Read the logs (errors can take up to 5 minutes to appear):

```run
Select-String -Path C:\ProgramData\Illumio\log\*.log -Pattern 'connect|heartbeat|Timeout' | Select-Object -Last 10
```

Within about 5 minutes win-01 shows **Offline** in **Workloads**.

**Fix it**, then restart the VEN:

```run
(Get-Content $h) | Where-Object { $_ -notmatch '192.0.2.10' } | Set-Content $h -Encoding ascii
Clear-DnsClientCache
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' restart
```

> [!IMPORTANT]
> **Remember:** the logs say *timed out*, not *DNS*. **Wrong address = DNS. Right address but no connection = network or firewall.**

---

**3) Ticket INC-2002 (lnx-01)**

*Customer: "lnx-01 stopped talking to the Illumio Console after last night's change window."*

```run
scenario start T2
```

**Clues** (use as few as you can):
1. Name first: does `getent hosts partner100.illum.io` give the PCE's real address?
2. Then the port: `nc -zv -w 5 partner100.illum.io 443`.
3. Right address but no connection: look at lnx-01's routes (`ip route`).

**Check** (CloudCLI): `scenario check T2`

<details>
<summary><b>🔓 Walkthrough</b></summary>

In the **lnx-01** tab:

```run
getent hosts partner100.illum.io
nc -zv -w 5 partner100.illum.io 443
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

The name is right; the port fails (`Invalid argument`); the VEN's test fails.

```run
ip route
```

**Blackhole** routes for the PCE's addresses. Remove them, test, restart the VEN:

```run
ip route flush type blackhole
nc -zv -w 5 partner100.illum.io 443
/opt/illumio_ven/illumio-ven-ctl restart
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

`204 pass`. lnx-01 is **Online** within about a minute. Then run `scenario check T2` in CloudCLI.

</details>

---

**4) Ticket INC-2003 (lnx-01)**

*Customer: "lnx-01 was restored from an old snapshot this morning and now the VEN can't connect."*

```run
scenario start T3
```

> [!IMPORTANT]
> Work this ticket from **CloudCLI** with `ssh lnx-01`: the lnx-01 tab may stop responding.

**Clues** (use as few as you can):
1. The name and the port are fine. Test the certificate: `openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify`
2. `grep -iE "certif|ssl|expired" /opt/illumio_ven_data/log/platform.log | tail -5`: look at the **dates** on the lines.
3. `date` and `timedatectl`.

**Check** (CloudCLI, after `exit`): `scenario check T3`

<details>
<summary><b>🔓 Walkthrough</b></summary>

In **CloudCLI**:

```run
ssh lnx-01
```

```run
openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify
grep -iE "certif|ssl|expired" /opt/illumio_ven_data/log/platform.log | tail -5
date
timedatectl
```

`certificate has expired`, log lines **3 years in the future**, time sync off. Fix the clock (if `date` isn't today, wait 10 seconds and run `chronyc makestep` again), then restart the VEN:

```run
systemctl enable --now chronyd
timedatectl set-ntp true
chronyc makestep
date
```

```run
/opt/illumio_ven/illumio-ven-ctl restart
exit
```

Then run `scenario check T3`.

> [!IMPORTANT]
> **Remember:** "certificate has expired" when the certificate is fine: **check the clock**.

</details>

---

**5) Ticket INC-2004 (lnx-01)**

*Customer: "Policy changes aren't reaching lnx-01 any more, and we think the VEN has stopped."*

```run
scenario start T4
```

lnx-01 may stay **Online** in the Console for about 15 minutes: don't wait for Offline.

**Clues** (use as few as you can):
1. Is the VEN running? `/opt/illumio_ven/illumio-ven-ctl status`
2. **Events**: is there an `agent.goodbye` from lnx-01?
3. Will it start again after a reboot? `systemctl is-enabled illumio-ven`

**Check** (CloudCLI): `scenario check T4`

<details>
<summary><b>🔓 Walkthrough</b></summary>

In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl status
systemctl is-enabled illumio-ven
tail -20 /opt/illumio_ven_data/log/agentmgr.log
```

Stopped, and **disabled** at boot. Fix both:

```run
systemctl enable illumio-ven
/opt/illumio_ven/illumio-ven-ctl start
/opt/illumio_ven/illumio-ven-ctl status
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

Then run `scenario check T4`.

> [!IMPORTANT]
> **Remember:** check the VEN is **running** and **enabled** before you test the network.

</details>

---

**6) Document your findings**

For each ticket, your notes should have: the customer's words, the evidence (commands, log lines with their times, the support report), the cause, the fix, and whether it needs escalating.

---

**Day 2 complete.** Save your notes. When your instructor says so, click **Next** to reach **Close Lab**.

---

🛠️ Advanced
===

> [!WARNING]
> Only if your instructor asks. All in the **CloudCLI** tab.

```run
vm-ssh-test
```

If win-01 fails, run this in the **win-01** tab:

```run
icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant Administrators:F /grant SYSTEM:F
```

```run
scenario list
```

To undo a ticket: `scenario reset <name>`.
