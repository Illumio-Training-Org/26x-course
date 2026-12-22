---
slug: lab
id: nnlehw0w7rbh
type: challenge
title: Illumio L1/L2 Lab
teaser: 'L1 and L2 labs: PLAN Sprint, Workloads and VEN States, VEN Troubleshooting,
  Logs & Support Reports'
notes:
- type: text
  contents: |-
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;700&display=swap" rel="stylesheet">
    <style>
      .splash-wrap { font-family: 'Montserrat', sans-serif; color: #d4d4d4; background: #141720; padding: 3% 4% 4% 4%; box-sizing: border-box; width: min(90vw, 1300px); position: relative; left: 50%; transform: translateX(-50%); }
      .splash-logo { width: 444px; max-width: 70%; height: auto; display: block; margin: 0 0 2.2em; }
      .splash-wrap h1 { font-family: 'Montserrat', sans-serif; font-size: 1.6em; font-weight: 700; line-height: 1.25; margin: 0 0 0.8em; white-space: nowrap; }
      .splash-wrap p { margin: 0 0 0.4em; font-size: 1em; }
      .splash-wrap ul { margin: 0 0 1.2em; padding: 0; list-style: none; }
      .splash-wrap li { margin: 0 0 0.35em; font-size: 0.8em; white-space: nowrap; }
      .splash-wrap li::before { content: "- "; }
      .splash-contact { margin: 0 0 1.4em; font-size: 1em; line-height: 1.5; }
      .splash-cta { font-size: 1em; font-weight: 700; }
    </style>
    <div class="splash-wrap">
      <img class="splash-logo" src="../assets/illumio-logo-splash.png" alt="Illumio" />
      <h1>Illumio Support Readiness for Partners - L1/L2</h1>
      <p>L1:</p>
      <ul>
        <li>PLAN Sprint</li>
        <li>Workloads and VEN States</li>
        <li>VEN Troubleshooting</li>
      </ul>
      <p>L2:</p>
      <ul>
        <li>PLAN Sprint</li>
        <li>Logs &amp; Support Reports</li>
      </ul>
      <div class="splash-contact">
        Illumio Training<br>
        training@illumio.com
      </div>
      <div class="splash-cta">Click &rsaquo; for a short video on using Instruqt</div>
    </div>
- type: video
  url: https://www.youtube.com/embed/_QALLe3DJpk
tabs:
- id: vnzjozyubplx
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: eij83az6s2a1
  title: Linux
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: aceuabg3w2wi
  title: Windows
  type: terminal
  hostname: win-01
- id: smyzfq90yvpd
  title: CloudCLI
  type: terminal
  hostname: cloud-client
  cmd: bash
difficulty: ""
timelimit: 0
enhanced_loading: null
---
🔑 Console
==========

![Illumio](../assets/illumio-logo-banner.png)

**[Click here to open the Illumio Console]([[ Instruqt-Var key="MAGICURL" hostname="cloud-client" ]])**

If the link doesn't open, copy this into a new browser tab:

```
[[ Instruqt-Var key="MAGICURL" hostname="cloud-client" ]]
```

---

📘 L1 - PLAN Sprint
==========

Onboard the Linux and Windows VMs.

**1) Create a Pairing Profile**

**Servers and Endpoints → Pairing Profiles → Add**:

- Name: `iah | Production | ordering`
- Enforcement: **Idle**
- Node Type: Server VEN
- Initial VEN Version: Current Default
- Labels:
  - Location: `iah` (new label)
    - Type `iah` in **Labels**
    - Click **+ iah (New Label)**
    - Choose **Location** as its type
  - Environment: `Production`
  - Application: `ordering`
- Uses Per Key: Unlimited Uses
- Key Lifespan: 6 Hours

**Save → Generate Key**

---

**2) Pair the Windows workload**

Copy the **Windows** pairing script from the profile. Run it in the **Windows** tab. Check the VEN pairs in **Idle** with the profile's labels.

---

**3) Pair the Linux workload**

Copy the **Linux** pairing script from the profile. Run it in the **Linux** tab. Check the VEN pairs in **Idle** with the profile's labels.

---

**4) Check the workloads**

**Servers and Endpoints → Workloads**. Click **Select Properties to Filter**, choose **Name**, type `-01` and press **Enter**.

Your workloads are **lnx-01** (the **Linux** tab) and **win-01** (the **Windows** tab).

---

**5) Add the Roles**

**Servers and Endpoints → Workloads**. Select each workload individually (tick its box), click **Edit Labels** and add the following:

- **lnx-01**: Role `Web`
- **win-01**: Role `db`

---

**6) Create a Deny policy**

**Segmentation → All Policies → Add → Add from Scratch**:

- Name: `Support-Lab-Policy`
- Scope:
  - Location: `iah`
  - Environment: `Production`
  - Application: `ordering`
- **Save**

**Add Rule**:

- Rule type: **Deny Rule** (it opens on **Override Deny Rule**: change it)
- Choose **Intra-Scope Rule**
- Source: IP list **Any (0.0.0.0/0 and ::/0)**
- Destination: **All Workloads**
- Services: **Telnet**, **NetBIOS**, **VNC**
- **Save**

**Duplicate and reverse it:**

- **Edit → Duplicate**
- **Save**
- **Reverse** the new rule
- **Save**

You now have two Deny Rules:

- **Any → All Workloads**
- **All Workloads → Any**

**Provision → Confirm & Provision**.

---

**7) Enforce: Selective**

**a) Test VNC before enforcing.** In the **Linux** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/5900" && echo "VNC port OPEN" || echo "VNC port BLOCKED"
```

**OPEN**: the rules are provisioned, but the workloads are still in Idle.

**b) Move both workloads, lnx-01 and win-01, to Selective.**

**c) Wait** until the **Policy Sync** of both lnx-01 and win-01 goes from **Active (Syncing)** back to **Active** (a couple of minutes).

**d) Test again** in the **Linux** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/5900" && echo "VNC port OPEN" || echo "VNC port BLOCKED"
```

**BLOCKED**. Still OPEN? Please allow a few minutes for the policy to sync and then retry.

**e) Check your work** in the **CloudCLI** tab:

```run
check-baseline
```

---

📘 L1 - Workloads and VEN States
==========

**1) VEN deployment requirements**

To confirm compatibility and the libraries required for a VEN install, [click here](https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html).

---

**2) Check your VENs in the Console**

**Servers and Endpoints → Workloads** (keep the `-01` filter). For **lnx-01** and **win-01**, check:

- **Connectivity**: **Online**
- **Enforcement**: **Selective**
- **Policy Sync**: **Active**

---

**3) Last heartbeat**

Click the **lnx-01** workload in the **Name** column of the **Workloads** page to reveal the VEN **Summary** information. Review the information on this page, and then note the **Last Heartbeat Received** value at the bottom of the page.

Repeat this exercise for the **win-01** workload.

---

**4) Connection and certificate checks**

The VEN must reach the PCE on **TCP 443** and trust its certificate.

In the **Linux** tab, check the port:

```run
timeout 5 bash -c "</dev/tcp/partner100.illum.io/443" && echo "443 OPEN" || echo "443 BLOCKED"
```

`443 OPEN` means port 443 is open.

Check the certificate:

```run
curl -sv -o /dev/null https://partner100.illum.io 2>&1 | grep -E 'Connected to|SSL certificate verify|< HTTP'
```

Note the line `SSL certificate verify ok`.

In the **Windows** tab, check the port:

```run
Test-NetConnection partner100.illum.io -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

`TcpTestSucceeded : True` means port 443 is open.

Check the certificate:

```run
Invoke-WebRequest https://partner100.illum.io -UseBasicParsing -Method Head | Select-Object StatusCode
```

`StatusCode 200` means Windows trusts the PCE's certificate.

---

📘 L1 - VEN Troubleshooting
==========

**1) Basic checks from the command line**

In the **Linux** tab:

```run
/opt/illumio_ven/illumio-ven-ctl help
```

```run
/opt/illumio_ven/illumio-ven-ctl version
```

```run
/opt/illumio_ven/illumio-ven-ctl status -v
```

```run
/opt/illumio_ven/illumio-ven-ctl check-env
```

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

```run
/opt/illumio_ven/illumio-ven-ctl restart
```

In the **Windows** tab:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' connectivity-test -v
```

> [!NOTE]
> Use `connectivity-test` with **`-v`**: without it, a pass prints nothing.

---

**2) Generate a support report**

In the **Linux** tab:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

Watch the log update and generate the report:

```run
L=/opt/illumio_ven_data/log/report.log; tail -n 5 -f $L & for i in $(seq 100); do tail -n 3 $L | grep -qi 'successfully sent report' && break; sleep 3; done; sleep 1; kill $!
```

`ERROR:: RPM DB stat command does not exist` lines are normal on Rocky Linux 9 and can be ignored.

Creation is complete when the log shows `Successfully created report`.

Then check the file:

```run
ls -l /opt/illumio_ven_data/reports/
```

Note that the file `illumio-agent-report.tgz` has been created.

See what's inside it:

```run
tar -tzf /opt/illumio_ven_data/reports/illumio-agent-report.tgz | cut -d/ -f2 | sort -u
```

Then find it in the Console: **Settings → Troubleshoot → VEN Support Bundles**.

---


**L1 complete.** Save your notes. L2 starts on a new lab: when your instructor says so, click **Next** to reach **Close Lab**.

---

📗 L2 - PLAN Sprint
==========

**1) Rebuild the baseline**

Today's lab is new. Repeat **L1 - PLAN Sprint** (above), steps 1 to 5:

- Pairing profiles `Support-Web` (lnx-01, Visibility Only) and `Support-DB` (win-01, Idle, then Visibility Only), with the same labels
- `Support-Lab-Policy`: Deny Rule, Source IP list **Any**, Destination Role `db`, Service `rdp`, provisioned
- lnx-01 and win-01 in **Selective**

Check it in the **CloudCLI** tab:

```run
check-baseline
```

---

**2) The VEN command line**

In the **Linux** tab:

```run
cd /opt/illumio_ven/
./illumio-ven-ctl --help
```

```run
./illumio-ven-ctl check-env
```

Review the `check-env` output: which checks pass, and what would a failure look like?

---

**3) Ticket INC-2001 (win-01)**

*Customer: "RDP to our database server win-01 is getting through again. Nobody changed the policy."*

Start it in the **CloudCLI** tab:

```run
scenario start T1
```

**Your task:** prove the customer is right, find why, fix it.

**Clues** (use as few as you can):
1. Test RDP from **lnx-01**, as in L1.
2. **Settings → Troubleshoot → Policy Check**, lnx-01 → win-01, `3389 TCP`. Does the Deny Rule still match?
3. The Deny Rule's Destination is Role `db`. What are win-01's labels now?

**Check** (CloudCLI):

```run
scenario check T1
```

<details>
<summary><b>🔓 Walkthrough</b></summary>

**a)** In the **Linux** tab (allow a couple of minutes after the ticket started):

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**OPEN**.

**b)** **Policy Check** lnx-01 → win-01, `3389 TCP`: no Deny Rule matches any more.

**c)** **Servers and Endpoints → Workloads → win-01**: Role **Web**, Environment **Development**. The rule targets Role `db` in Environment `Production`, so it no longer applies to win-01.

**d)** **Edit** win-01's labels back to Role `db` and Environment `Production`, **Save**. Wait for **Policy Sync** to show **Active**, then test RDP again: **BLOCKED**.

**e)** Run `scenario check T1`.

> [!IMPORTANT]
> **Remember:** policy follows **labels**. A wrong label on a workload changes which rules apply to it, without anyone touching the policy.

</details>

**Notes:** write it up with CASE (Capture, Assign, Support, Escalate).

---

**4) Enforce: Full (win-01)**

**a)** In the **Linux** tab, test SSH to win-01 (lnx-01's app uses it every 30 s):

```run
timeout 5 bash -c "</dev/tcp/win-01/22" && echo "SSH port OPEN" || echo "SSH port BLOCKED"
```

**OPEN** in Selective: only Deny Rules are enforced.

**b)** Set **win-01** to **Full**. (In the Enforcement menu, scroll down to see **Full**.) Wait for its **Policy Sync** to show **Active**.

**c)** Test again:

```run
timeout 5 bash -c "</dev/tcp/win-01/22" && echo "SSH port OPEN" || echo "SSH port BLOCKED"
```

**BLOCKED**: no rule allows it. The app's own log shows it too:

```run
tail -5 /var/log/app-check.log
```

**d)** **Policy Check** lnx-01 → win-01, `22 TCP`: what does it say now?

**e)** Set **win-01** back to **Selective**.

> [!NOTE]
> If the **Windows** tab stops responding while win-01 is in Full, set win-01 to **Selective** and wait for the tab to come back.

**Optional - the Map.** **Explore → Map**, Destination Role `db`, **Run**: look for the blocked TCP 22 flows from Web (15-30 minutes to appear).

---

📗 L2 - Logs & Support Reports
==========

**How the tickets work.** `scenario start <name>` breaks something; `scenario check <name>` tells you if it's fixed. Use the **Clues** first, the **Walkthrough** if you're stuck. Write each ticket up with **CASE** in your notes.

**If a tab stops responding**, reach the server from **CloudCLI**: `ssh lnx-01`, or `ssh instruqt@win-01` (type `yes` the first time; `exit` to leave).

---

**1) Warm-up: logs and a support report (nothing is broken)**

In the **Linux** tab.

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

In the **Windows** tab.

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

In the **Linux** tab:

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

In the **Linux** tab:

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

📗 L2 - Evidence Collection (CASE) - TBC
==========

### A failed install

**1) Start the ticket** in the **CloudCLI** tab:

```run
scenario start install
```

It unpairs lnx-01 and makes it behave like the customer's server (**INC-1001**).

**2) Reproduce it.** Copy the **Linux** pairing script from `iah | Production | ordering` and run it in the **Linux** tab. It ends with `Illumio Package installation ...FAILED`.

**3) Capture.** Record in your notes: the exact error, the OS and version, the VEN version, the time, new install or reinstall.

```run
cat /etc/os-release
```

```run
tail -30 /var/log/illumio_install.log
```

**4) Assign.** What type of case is it: UI, VEN, Policy or Other? Install, pairing or activation? Break/fix or the customer's configuration?

**5) Support.**

- Check the pairing profile: **Servers and Endpoints → Pairing Profiles → iah | Production | ordering** (labels, enforcement, key uses and lifespan).
- Check the error against the [VEN package dependencies](https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html) page.
- Take two screenshots: the FAILED output, and the pairing script.
- Find and fix the cause:

```run
cat /etc/dnf/dnf.conf
```

```run
sed -i '/^exclude=libnfnetlink/d' /etc/dnf/dnf.conf
dnf install -y libnfnetlink
```

- Run the pairing script again, and check lnx-01 is **Online**.
- Generate a support report:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

**6) Escalate?** Does this case need Illumio Support? What would the escalation package contain if the fix hadn't worked?

**Check** (CloudCLI), after a minute for the report:

```run
scenario check install
```

<details>
<summary><b>Suggested CASE notes</b></summary>

```
INC-1001 - lnx-01
C - Capture:  VEN reinstall fails on lnx-01 (Rocky Linux 9) with the iah | Production | ordering
              pairing script: "Illumio Package installation ...FAILED".
A - Assign:   VEN case, installation. Customer OS configuration, not a product fault.
S - Support:  illumio_install.log: "requires libnfnetlink.so.0", "filtered out by
              exclude filtering". /etc/dnf/dnf.conf had exclude=libnfnetlink*.
              Removed it, installed libnfnetlink, re-paired: SUCCESSFULLY paired,
              Online. Support report generated. Profile checked: correct.
E - Escalate: No. Fixed. Ask the customer who added the exclude.
```

</details>

**Finally:** lnx-01 re-paired in **Idle**, without its Role. **Edit** it: Role `Web`, Enforcement **Selective**, **Save**.

---

### Policy Check and a HAR file

For a **Console** (UI) case, Illumio Support asks for a **HAR file**: a recording of the Console page's requests and responses.

**1) Policy Check.** **Settings → Troubleshoot → Policy Check**:

- Source: Workloads `lnx-01`
- Destination: Workloads `win-01`
- Destination Port and Protocol: `5900 TCP`
- **Check**

Read the **Result** banner and **Match Rules**: your Deny Rules from PLAN Sprint (**Any → All Workloads** and **All Workloads → Any**).

**2) Open the tools.** On the same page, in **that same browser tab**, open **Developer Tools** (F12, or Cmd+Option+I on a Mac) → **Network**.

**3) Get ready to record:**

- **Chrome:** tick **Keep log** (or **Preserve log**), click **All**, then **⊘** to clear the list.
- **Firefox:** **cog ⚙** at the right of the Network toolbar → tick **Persist Logs**. Click **All**, then the **bin** to clear the list.

**4) Record.** Click **Check** again.

**5) Save the HAR file:**

- **Chrome:** **down arrow ⤓** in the Network toolbar → **Save**.
- **Firefox:** **cog ⚙** → **Save All as HAR**.

**6) Find your request.** Type `policy_check` in the Network tab's **filter** box. Look at the `fetch` (Chrome) or `GET` (Firefox) rows, not `preflight` / `OPTIONS`. Check each row's **Status** (`200` = answered), **Time** and **Response**.

> [!IMPORTANT]
> A HAR file can contain your **session cookies**: only share it with Illumio Support.

---

**L2 complete.** Save your notes. When your instructor says so, click **Next** to reach **Close Lab**.

---

🛠️ Advanced
===

> [!WARNING]
> Only if your instructor asks. All in the **CloudCLI** tab.

To show all the lab's credentials:

```run
. /root/.l1l2-env; . /root/.pce-sa-key
echo "PCE:                    $AUTOACCOUNT_PCE_FQDN"
echo "Org ID:                 $AUTOACCOUNT_ORG_ID"
echo "API key:                api_$AUTOACCOUNT_APIKEY_ID"
echo "API secret:             $AUTOACCOUNT_APIKEY_SECRET"
echo "Service-account key:    $SA_KEY_USER (role $SA_ROLE)"
echo "Service-account secret: $SA_KEY_SECRET"
```

```run
vm-ssh-test
```

If win-01 fails, run this in the **Windows** tab:

```run
icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant Administrators:F /grant SYSTEM:F
```

```run
scenario list
```

To undo a ticket: `scenario reset <name>`.
