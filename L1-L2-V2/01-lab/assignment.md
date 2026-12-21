---
slug: lab
id: nnlehw0w7rbh
type: challenge
title: Illumio L1/L2 Lab
teaser: 'Day 1 (L1) and Day 2 (L2) labs: PLAN Sprint 1, Onboarding, VEN Troubleshooting
  & Tampering, Logs & Support Reports'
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
      <p>Day 1 - L1:</p>
      <ul>
        <li>PLAN Sprint 1</li>
        <li>Onboarding: Workloads &amp; VEN States</li>
        <li>VEN Troubleshooting &amp; Tampering</li>
      </ul>
      <p>Day 2 - L2:</p>
      <ul>
        <li>PLAN Sprint 1</li>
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
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: aceuabg3w2wi
  title: win-01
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
> [!NOTE]
> **Day 2?** Day 2 starts on a new lab: scroll down to **📗 Day 2 - PLAN Sprint 1**.

🔑 Console
==========

![Illumio](../assets/illumio-logo-banner.png)

**[Click here to open the Illumio Console]([[ Instruqt-Var key="MAGICURL" hostname="cloud-client" ]])**

If the link doesn't open, copy this into a new browser tab:

```
[[ Instruqt-Var key="MAGICURL" hostname="cloud-client" ]]
```

**Your PCE** is `partner100.illum.io`. **Your workloads** are **lnx-01** (Web) and **win-01** (DB). The other workloads in the Console are simulated.

**Lab tips:** **▶ run** buttons run in the tab that's open. In the **win-01** tab, use **Esc** or **Backspace**, not **Ctrl+C** (it adds `╚` characters). Keep your notes in a document on your own computer: the lab is deleted at the end of the day.

---

📘 Day 1 - PLAN Sprint 1
==========

**1) Pair lnx-01 (Web)**

**Servers & Endpoints → Pairing Profiles → Add**:

- Name: `Support-Web`, Enforcement: **Visibility Only**, Node Type: Server VEN, Initial VEN Version: Current Default
- Labels: Role `Web`, Application `support`, Environment `Production`, Location `lab`. Create any that don't exist yet in **Label Management → Labels → Add**.
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours → **Save → Generate Key**

Copy the **Linux** pairing script and run it in the **lnx-01** tab.

---

**2) Pair win-01 (DB)**

**Servers & Endpoints → Pairing Profiles → Add**:

- Name: `Support-DB`, Enforcement: **Idle**, Node Type: Server VEN, Initial VEN Version: Current Default
- Labels: Role **`db`**, Application `support`, Environment `Production`, Location `lab`
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours → **Save → Generate Key**

Copy the **Windows** pairing script and run it in the **win-01** tab.

Then set **win-01** to **Visibility Only**: **Servers & Endpoints → Workloads → win-01 → Edit**, Enforcement **Visibility Only**, **Save**.

**Check:** **Servers & Endpoints → Workloads** (search `-01`): both **Online**, **Visibility Only**, with their profile's labels.

---

**3) Create a Deny policy**

**Segmentation → All Policies → Add → Add from Scratch**. Name: `Support-Lab-Policy`, scope: Application `support`, Environment `Production`, Location `lab`.

Click **Add Rule**. It opens with **Override Deny Rule** selected: change it to **Deny Rule**, then choose **Intra-Scope Rule**:

- Source: IP list **Any (0.0.0.0/0 and ::/0)**
- Destination: Role `db`
- Service: `rdp` (TCP 3389), not `S-RDP`

**Save**, then **Provision → Confirm & Provision**.

---

**4) Enforce: Selective**

**a) Test RDP before enforcing.** In the **lnx-01** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**OPEN**: the rule is provisioned, but win-01 is still in Visibility Only.

**b) Set lnx-01 and win-01 to Selective.**

**c) Wait** until win-01's **Policy Sync** goes from **Active (Syncing)** back to **Active** (a couple of minutes).

**d) Test again** in the **lnx-01** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**BLOCKED**. Still OPEN? Wait a minute and try again.

**e) Check your work** in the **CloudCLI** tab:

```run
check-baseline
```

---

**5) Analyse on the Map**

> [!NOTE]
> Traffic takes **15-30 minutes** after pairing to appear. If the Map is empty, carry on with the next section and come back.

**Explore → Map**:

1. Set **Destination** to Application `support`, then click **Run**.
2. Double-click **lab → Production → support** until you reach **Web** and **db**.
3. Click the **Web → db** line and open its **Traffic** tab:

- **TCP 22**: lnx-01's app checking its database every 30 s. Allowed.
- **TCP 3389**: lnx-01 trying RDP every minute. **Denied** by your Deny Rule.

Compare the **Draft** and **Reported** Policy Decision columns, and click **Run** again after a few minutes.

---

📘 Day 1 - Onboarding: Workloads & VEN States
==========

**1) VEN deployment requirements**

**a) Packages.** Open [VEN OS Support and Package Dependencies](https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html) and find the packages the VEN needs on **Rocky Linux 9** and on **Windows Server**.

**b) Connection to the PCE.** The VEN must reach the PCE on **TCP 443**.

In the **lnx-01** tab:

```run
nc -zv -w 5 partner100.illum.io 443
```

In the **win-01** tab:

```run
Test-NetConnection partner100.illum.io -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

---

**2) Managed or unmanaged?**

**Servers & Endpoints → Workloads**. Find a **managed** workload (lnx-01) and an **unmanaged** one (no VEN).

Discuss with your instructor where rules are programmed when the VEN is:

- on both the source and the destination
- only on the source
- only on the destination

---

**3) Enforcement modes**

Tick **lnx-01** in **Workloads** and open the **Enforcement** menu above the list. **Just look, don't change it.**

Which mode would you choose for each of these? Discuss with your instructor:

1. A new customer wants to see their traffic before blocking anything.
2. Block RDP to the database servers, and nothing else.
3. Only allow the traffic the application needs.
4. Install the VEN now, but leave the server's firewall exactly as it is.

<details>
<summary><b>Suggested answers</b></summary>

1. Visibility Only
2. Selective
3. Full
4. Idle

</details>

---

**4) Connectivity and Policy Sync states**

Open **lnx-01** in **Workloads**. Find **Connectivity**, **Policy Sync** and **Last Heartbeat Received**.

Now suspend its VEN. In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl suspend
```

Refresh lnx-01's page: **Policy Sync** shows **Suspended**, **Connectivity** stays **Online**. In **Settings → Troubleshoot → Events** (click **Run**), find the suspend event.

Restore it:

```run
/opt/illumio_ven/illumio-ven-ctl unsuspend
```

---

**5) Heartbeats and going Offline**

**a) Offline timer.** **Settings → Servers & Endpoints → Offline Timers → Server**. **Disconnect and Quarantine Timer** should be a **Custom timeout** of **5 minutes**. If it says 1 hour: **Edit → Disconnect and Quarantine Timer → Custom timeout → Wait Time `5` Minutes → Save**.

> [!IMPORTANT]
> **5 minutes is a lab setting, to speed things up.** The default is **1 hour**. Always check the customer's Offline Timers before you trust **Online** / **Offline** in their Console.

**b) Last heartbeat from the VEN's side.** In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

Compare its **Last Successful HB** with **Last Heartbeat Received** on lnx-01's page.

---

📘 Day 1 - VEN Troubleshooting & Tampering
==========

**1) Basic checks from the command line**

In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl version
/opt/illumio_ven/illumio-ven-ctl status
```

```run
/opt/illumio_ven/illumio-ven-ctl check-env
```

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

In the **win-01** tab:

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

In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

It runs in the background. Watch its log, then check the file:

```run
tail -n 5 /opt/illumio_ven_data/log/report.log
```

```run
ls -l /opt/illumio_ven_data/reports/
```

Done when the log shows `Successfully created report` and `successfully sent report`, and `illumio-agent-report.tgz` is listed.

Then find it in the Console: **Settings → Troubleshoot → VEN Support Bundles**.

---

**3) Tamper with the firewall**

lnx-01 is in **Selective**. In the **lnx-01** tab, look at the rules, then flush them:

```run
nft list ruleset | head -40
```

```run
nft flush ruleset
```

Wait a minute and list the ruleset again: the VEN has put its rules back. Find the evidence in two places:

- **Console:** **Settings → Troubleshoot → Events** (click **Run**): a firewall tampering event for lnx-01.
- **Workload:**

```run
grep -i tamper /opt/illumio_ven_data/log/platform.log | tail
```

Compare the times.

---

### Evidence collection: a failed install (CASE)

**1) Start the ticket** in the **CloudCLI** tab:

```run
scenario start install
```

It unpairs lnx-01 and makes it behave like the customer's server (**INC-1001**).

**2) Reproduce it.** Copy the **Linux** pairing script from `Support-Web` and run it in the **lnx-01** tab. It ends with `Illumio Package installation ...FAILED`.

**3) Capture.** Record in your notes: the exact error, the OS and version, the VEN version, the time, new install or reinstall.

```run
cat /etc/os-release
```

```run
tail -30 /var/log/illumio_install.log
```

**4) Assign.** What type of case is it: UI, VEN, Policy or Other? Install, pairing or activation? Break/fix or the customer's configuration?

**5) Support.**

- Check the pairing profile: **Servers & Endpoints → Pairing Profiles → Support-Web** (labels, enforcement, key uses and lifespan).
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
C - Capture:  VEN reinstall fails on lnx-01 (Rocky Linux 9) with the Support-Web
              pairing script: "Illumio Package installation ...FAILED".
A - Assign:   VEN case, installation. Customer OS configuration, not a product fault.
S - Support:  illumio_install.log: "requires libnfnetlink.so.0", "filtered out by
              exclude filtering". /etc/dnf/dnf.conf had exclude=libnfnetlink*.
              Removed it, installed libnfnetlink, re-paired: SUCCESSFULLY paired,
              Online. Support report generated. Profile checked: correct.
E - Escalate: No. Fixed. Ask the customer who added the exclude.
```

</details>

**Finally:** lnx-01 re-paired in **Visibility Only**. Set it back to **Selective**.

---

### Evidence collection: Policy Check and a HAR file

For a **Console** (UI) case, Illumio Support asks for a **HAR file**: a recording of the Console page's requests and responses.

**1) Policy Check.** **Settings → Troubleshoot → Policy Check**:

- Source: Workloads `lnx-01`
- Destination: Workloads `win-01`
- Destination Port and Protocol: `3389 TCP`
- **Check**

Read the **Result** banner and **Match Rules**: your Deny Rule from PLAN Sprint 1.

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

**Day 1 complete.** Save your notes. Day 2 starts on a new lab: when your instructor says so, click **Next** to reach **Close Lab**.

---

📗 Day 2 - PLAN Sprint 1
==========

**1) Rebuild the baseline**

Today's lab is new. Repeat **Day 1 - PLAN Sprint 1** (above), steps 1 to 4:

- Pairing profiles `Support-Web` (lnx-01, Visibility Only) and `Support-DB` (win-01, Idle, then Visibility Only), with the same labels
- `Support-Lab-Policy`: Deny Rule, Source IP list **Any**, Destination Role `db`, Service `rdp`, provisioned
- lnx-01 and win-01 in **Selective**

Check it in the **CloudCLI** tab:

```run
check-baseline
```

---

**2) The VEN command line**

In the **lnx-01** tab:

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
1. Test RDP from **lnx-01**, as in Day 1.
2. **Settings → Troubleshoot → Policy Check**, lnx-01 → win-01, `3389 TCP`. Does the Deny Rule still match?
3. The Deny Rule's Destination is Role `db`. What are win-01's labels now?

**Check** (CloudCLI):

```run
scenario check T1
```

<details>
<summary><b>🔓 Walkthrough</b></summary>

**a)** In the **lnx-01** tab (allow a couple of minutes after the ticket started):

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**OPEN**.

**b)** **Policy Check** lnx-01 → win-01, `3389 TCP`: no Deny Rule matches any more.

**c)** **Servers & Endpoints → Workloads → win-01**: Role **Web**, Environment **Development**. The rule targets Role `db` in Environment `Production`, so it no longer applies to win-01.

**d)** **Edit** win-01's labels back to Role `db` and Environment `Production`, **Save**. Wait for **Policy Sync** to show **Active**, then test RDP again: **BLOCKED**.

**e)** Run `scenario check T1`.

> [!IMPORTANT]
> **Remember:** policy follows **labels**. A wrong label on a workload changes which rules apply to it, without anyone touching the policy.

</details>

**Notes:** write it up with CASE (Capture, Assign, Support, Escalate).

---

**4) Enforce: Full (win-01)**

**a)** In the **lnx-01** tab, test SSH to win-01 (lnx-01's app uses it every 30 s):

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
> If the **win-01** tab stops responding while win-01 is in Full, set win-01 to **Selective** and wait for the tab to come back.

**Optional - the Map.** **Explore → Map**, Destination Role `db`, **Run**: look for the blocked TCP 22 flows from Web (15-30 minutes to appear).

---

📗 Day 2 - Logs & Support Reports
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
