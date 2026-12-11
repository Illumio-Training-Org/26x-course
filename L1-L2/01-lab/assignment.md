---
slug: lab
id: okes37smfi2f
type: challenge
title: Illumio L1/L2 Lab
teaser: Deploy, break and fix Illumio VENs, then build escalation-ready support cases
  with CASE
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
      <p>In this lab you will:</p>
      <ul>
        <li>Deploy VENs on Linux and Windows workloads</li>
        <li>Read workload, connectivity and policy sync states</li>
        <li>Break and fix VENs: install, DNS, port 443, certificates, services, labels and modes</li>
        <li>Collect support reports and read VEN logs</li>
        <li>Build escalation-ready cases with CASE: Capture, Assign, Support, Escalate</li>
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
- id: zgdv7sycbneh
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: zso9zefvqtim
  title: Support Pages
  type: service
  hostname: cloud-client
  path: /
  port: 8090
- id: xrwxcxxcdr1m
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: jsfwbjxemeuc
  title: win-01
  type: terminal
  hostname: win-01
- id: 7d5jyue8xemf
  title: lnx-02
  type: terminal
  hostname: lnx-02
  cmd: bash
- id: 7ayovrrnuwbn
  title: win-02
  type: terminal
  hostname: win-02
- id: w4bh6kr7mhkb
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

🧭 How this lab works
==========

| Workload | OS | Role in the lab |
|---|---|---|
| **lnx-01** | Linux | **Web** server, checks the database on win-01 using SSH every 30 s |
| **win-01** | Windows | **DB** server |
| **lnx-02** | Linux | Break/fix. Web client: browses lnx-01 on 8080 and tries RDP to win-01 every 60 s |
| **win-02** | Windows | Break/fix |

- **Faults on demand.** Faults are started from the **CloudCLI** tab with `scenario`. Run `scenario list` to see the support tickets. `scenario start <name>` breaks something, and `scenario check <name>` tells you when it's fixed. Your instructor can undo one with `scenario reset <name>`.
- **CASE.** Every ticket is worked through **C**apture, **A**ssign, **S**upport, **E**scalate.
- **Support Pages tab.** Every ticket has its own page with the customer's description, a **status**, a **notes** box and a **Check my fix** button. Keep your findings there as you work: error text, log lines, versions, the cause and the fix. Notes save as you type, but only last for this lab, so click **Download my cases** before you close it.

- **VEN command line.** On Linux: `/opt/illumio_ven/illumio-ven-ctl <command>`. On Windows (PowerShell): `& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' <command>`.
- **Day 1 is L1, Day 2 is L2.** Each day starts with a fresh lab, so Day 2 begins by rebuilding the Day 1 baseline.

---

📘 L1 - Part 1: PLAN Sprint
==========

**PLAN**: **P**air, **L**abel, **A**nalyse, e**N**force. Pair the two clean workloads, label them, enforce a Deny Rule, then analyse the result on the Map.

**1) Pair lnx-01 (Web)**

Create the first pairing profile: **Servers and Endpoints → Pairing Profiles → Add**:

- Name: `Support-Web`, Enforcement: **Visibility Only**, Node Type: Server VEN, Initial VEN Version: Current Default
- Labels: Role `Web`, Application `support`, Environment `Production`, Location `lab`. Some of these already exist in the org; create any that don't (**Labels → Add**).
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours → **Save → Generate Key**

Copy the **Linux** pairing script and run it in the **lnx-01** tab.

---

**2) Pair win-01 (DB)**

Create the second pairing profile: **Servers and Endpoints → Pairing Profiles → Add**:

- Name: `Support-DB`, Enforcement: **Visibility Only**, Node Type: Server VEN, Initial VEN Version: Current Default
- Labels: Role **`db`**, Application `support`, Environment `Production`, Location `lab`
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours → **Save → Generate Key**

Copy the **Windows** pairing script and run it in the **win-01** tab.

**Servers and Endpoints → Workloads**: lnx-01 and win-01 both show **Online**, in **Visibility Only**, with their profile's labels.

---

**3) Create a Deny policy**

**Segmentation → Policies → Add → Add from Scratch**. Name: `Support-Lab-Policy`, scope: Application `support`, Environment `Production`, Location `lab`. Add a **Deny Rule**:

- Source: IP list **Any (0.0.0.0/0 and ::/0)** (so it also covers workloads with no VEN)
- Destination: Role `db`
- Service: `RDP` (TCP 3389)

**Save**, then **Provision**.

---

**4) Enforce: Selective**

Selective enforces Deny Rules only, so the app check keeps working while RDP to the DB server is blocked. The Deny Rule is enforced by the **destination**, win-01.

**a) Test RDP before enforcing.** lnx-02 tries RDP to win-01 every minute. Try it yourself in the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It says **OPEN**: the Deny Rule is provisioned, but win-01 is still in Visibility Only, so nothing is enforced.

**b) Change the mode.** Set **lnx-01** and **win-01** to **Selective**.

**c) Wait for the policy to reach win-01.** This takes a couple of minutes. On **Servers and Endpoints → Workloads**, win-01's **Policy Sync** shows **Syncing**, then back to **Active**, and its **Last Applied Policy** time updates: that's when it started blocking.

**d) Test RDP again** in the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It now says **BLOCKED**. If it still says OPEN, wait a minute and try again.

**e) Check your work** (CloudCLI):

```run
check-baseline
```

---

**5) Verify on the Map**

> [!NOTE]
> Traffic takes **15-30 minutes** to appear after pairing. Workloads show up sooner. If you see no flows yet, carry on with **L1 - Part 2: Workloads and VEN states** (the next section below), then come back here. Check the **Timestamp** at the top right of the Map and click **Run** to refresh.

**Explore → Map**, filter by Application `support`, then click the **db** group (or the Web → db line) and open its **Traffic** tab:

- **Web → db, TCP 22**: lnx-01's app checking its database every 30 s. Still allowed: Selective only enforces Deny Rules.
- **IP List (rfc1918) → db, TCP 3389**: this is **lnx-02** attempting RDP to win-01 every minute.

  > [!IMPORTANT]
  > **Why does lnx-02 appear as an IP List?** lnx-02 is **not paired yet** (you pair it in L1 Part 4), so the Console has no workload, name or labels for it, only its IP address. The Map matches that private address to the built-in `rfc1918` IP list and draws it as the **IP List** bubble. Once lnx-02 is paired, the same RDP traffic shows as coming from a labelled workload.
  >
  > **Prove it** in the **lnx-02** tab:
  >
  > ```
  > hostname -I
  > systemctl cat web-client
  > ```
  >
  > The address is a private `10.x` address, so it falls in the `rfc1918` IP list. The `web-client` service is what makes the connections: every minute it browses lnx-01:8080 and opens a TCP connection to win-01:3389. There's no real RDP user, but that connection is all the VEN needs to report it as RDP. It's the same connection you tested in step 4.
  >
  > ***
  >
  > **Console side:** two more ways to see lnx-02's address from the Console:
  >
  > - **Workloads:** **Servers and Endpoints → Workloads**, search for `win-01`, select the workload, open the **Denied Traffic** tab and click **Run**. It lists the denied RDP connections, including the **source IP** of lnx-02.
  > - **Export:** click **Export** above the Map's traffic table. The CSV has a **Source IP** column, and the 3389 rows show the same address as `hostname -I`.

  Read both decision columns:

  | When | Draft Policy Decision | Reported Policy Decision |
  |---|---|---|
  | Before step 3 | No Rule | No Rule |
  | After step 3 (Provision), win-01 still Visibility Only | **Unenforced Deny** | No Rule |
  | After step 4 (Selective) and **Run** | **Denied** | No Rule, for the older flows |
  | About 15-30 min after **pairing**, then **Run** | Denied | **Denied** (a red line on the Map) |

  If you were quick with steps 3-4, you may see **Denied** straight away and never see Unenforced Deny. The wait runs from pairing, not from when you changed the rule.

  ***

  **Draft** is the Console working out what your rules say, so it changes as soon as you click **Run**. **Reported** is what win-01's VEN actually did to each connection, so it only changes for new connections after enforcement, with the usual reporting delay. *Draft says deny, Reported says allowed* can mean two things:

  - **Older flows still being reported:** normal, and it clears within about 15 minutes. You saw this here: the RDP test said BLOCKED straight away, but the Map took a while to show Denied.
  - **New flows still allowed after the workload's Last Applied Policy time:** the policy is right but isn't being enforced (wrong enforcement mode, VEN suspended or offline, policy sync problem). This is a classic support ticket. To tell the two apart, compare the flow's **Last Detected** time (**Customize columns**) with win-01's **Last Applied Policy** time, or test the connection live.
- **Platform traffic**: DNS, NTP and metadata to *link local*, and Instruqt's `sandbox-agent` on 15778/15779. Not every flow on the Map is the customer's application.

---

📘 L1 - Part 2: Workloads and VEN states
==========

**1) Managed or unmanaged?**

**Servers and Endpoints → Workloads**. lnx-01 and win-01 are **managed** (they run a VEN). The Project Crystal workloads simulate a busy datacenter. Find an **unmanaged** workload (no VEN).

Discuss with your instructor where rules are programmed when:

- the VEN is on both sides
- the VEN is only on the source
- the VEN is only on the destination

---

**2) Enforcement modes**

Open **lnx-01** → **Summary**. Match each mode to what it does:

- **Idle**: VEN installed, no firewall changes, no traffic reported
- **Visibility Only**: traffic reported, nothing blocked
- **Selective**: only Deny Rules enforced
- **Full**: default deny; only what an Allow Rule permits gets through

Which mode would you choose for a customer's first week? For a PCI database?

---

**3) Connectivity and policy sync states**

On the workload page, find the **Connectivity** state (Online / Offline / Suspended) and the **Policy Sync** state (Active, Active Syncing, Staged, Error, Warning, Suspended).

**Settings → Servers and Endpoints → Offline Timers → Server** tab: check that **Disconnect and Quarantine Timer** shows a **Custom timeout** of **5 minutes** (300 seconds, the minimum). If it still says 1 hour, click **Edit → Disconnect and Quarantine Timer → Custom timeout → Wait Time `5` Minutes → Save**.

> [!IMPORTANT]
> **5 minutes is NOT the default. This lab sets it artificially, only to speed things up.** The real default for server VENs is **Wait 1 hour**, and that is what customers will normally have. The VEN sends a heartbeat every 5 minutes. With the lab's 5-minute setting, a VEN that stops talking to the PCE shows **Offline** about 5 minutes later. In a customer's org with the default, the same VEN can stay **Online** in the Console for up to an hour after it lost contact. Always check the customer's Offline Timers before you trust the Console's Online/Offline state.

---

**4) VEN command line**

In the **lnx-01** tab:

```run
cd /opt/illumio_ven/
./illumio-ven-ctl --help
```
```run
./illumio-ven-ctl version
./illumio-ven-ctl status
```
```run
./illumio-ven-ctl check-env
```
```run
./illumio-ven-ctl connectivity-test -v
```

In the **win-01** tab, the Windows version of `status`:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

---

**5) Suspend a VEN**

On **lnx-01**:

```run
/opt/illumio_ven/illumio-ven-ctl suspend
```

In the Console, lnx-01 shows **Suspended**: its rules are removed and an event is raised (**Troubleshoot → Events**). Suspension is how support takes the VEN's firewall out of the picture during an outage. Now restore it:

```run
/opt/illumio_ven/illumio-ven-ctl unsuspend
```

---

📘 L1 - Part 3: VEN troubleshooting and tampering
==========

**1) Generate a support report**

A support report is the VEN's logs, settings and system details in one file. It's the first thing Illumio Support asks for.

**a) Start the report.** Click into the **lnx-01** tab, then click **Run**:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

The command returns straight away with *"The report is being generated in the background"*.

**b) Monitor the report log.** In the **lnx-01** tab, click **Run** to see the latest lines of the log:

```run
tail -n 5 /opt/illumio_ven_data/log/report.log
```

Click **Run** again every few seconds until you see both:

- `Successfully created report`: the report is built
- `successfully sent report`: it has **also been sent to the PCE**

This usually takes under a minute.

**c) Check the report file was created.** In the **lnx-01** tab, click **Run**:

```run
ls -l /opt/illumio_ven_data/reports/
```

You should see `illumio-agent-report.tgz` with today's time. Each new report replaces the previous one.

---

**2) Tamper with the firewall**

On **lnx-01** (in Selective), look at the Illumio rules, then flush them:

```run
nft list ruleset | head -40
```
```run
nft flush ruleset
```

Wait a minute and list the ruleset again. The VEN puts its rules back. Then find the evidence in **two places**:

- **In the Console** (what the PCE was told): **Troubleshoot → Events**, a firewall tampering event for lnx-01.
- **On the workload** (the VEN's own log), in the **lnx-01** tab:

```run
grep -i tamper /opt/illumio_ven_data/log/platform.log | tail
```

Compare the times: they should match. If a VEN can't reach the PCE, the log is the only evidence you'll have.

---

📘 L1 - Part 4: Evidence collection
==========

A customer can't install the VEN. Work the ticket through **CASE**: **C**apture, **A**ssign, **S**upport, **E**scalate, the support method this course uses (steps 3-6 below).

**1) Start the ticket** (CloudCLI):

```run
scenario start install
```

---

**2) Reproduce it**

Copy the **Linux** pairing script from `Support-Web` and run it in the **lnx-02** tab. It ends with:

```
Illumio Package installation .........FAILED
Workload has FAILED pairing with Illumio
See /var/log/illumio_install.log for more details
```

The pairing script only tells you *that* it failed. The **install log** tells you *why*. In the **lnx-02** tab:

```run
tail -30 /var/log/illumio_install.log
```

Near the end of the log, find these lines:

```
Problem: package illumio-ven-... requires libnfnetlink.so.0()(64bit), but none of the providers can be installed
  - package libnfnetlink-... from baseos is filtered out by exclude filtering
error: Failed dependencies:
        libnfnetlink.so.0()(64bit) is needed by illumio-ven-...
Package installation failed
```

> [!IMPORTANT]
> **What the log is telling you:**
> - The VEN needs the library **`libnfnetlink.so.0`**, and it isn't installed on lnx-02.
> - The package that provides it, **`libnfnetlink`**, *is* available from the OS repository (`baseos`).
> - But dnf **won't install it**, because it is **filtered out by exclude filtering**: something in dnf's settings tells it to skip this package.
>
> So this isn't an Illumio product fault. It's the customer's OS configuration stopping a required library from installing.

---

**3) Capture**

The support ticket **INC-1001** needs to be updated. Discuss with your instructor: what information would you add to the case? Add it to INC-1001's notes in the **Support Pages** tab. Think about:

- What exactly failed? Which error text from the install log would you include?
- Is this a new install or a reinstall? What changed on the server?
- The OS and version. In the **lnx-02** tab:

```run
cat /etc/os-release
```

<details>
<summary><b>Suggested answer</b> (open after your discussion)</summary>

| Information | From this lab |
|---|---|
| **Summary** | VEN install fails on lnx-02 when running the Console pairing script |
| **Workload** | Hostname `lnx-02`, and its IP address (`hostname -I`) |
| **OS and version** | Rocky Linux 9 (`/etc/os-release`); the pairing script detected `[x86_64][CentOS][9.4]` |
| **VEN version** | The `EXPECTED_VERSION` line in the pairing output |
| **Pairing profile** | `Support-Web`, and the PCE address |
| **When** | Date and time of the failure, from the timestamps in `illumio_install.log` |
| **What the customer sees** | `Illumio Package installation ...FAILED` and "Workload has FAILED pairing" |
| **Evidence** | The exact lines from `/var/log/illumio_install.log`: requires `libnfnetlink.so.0()(64bit)`, `filtered out by exclude filtering`, `Failed dependencies` |
| **Scope** | New install, one server only. Has anything changed on the server recently? |
| **Steps already taken** | Reproduced the failure and read the install log |
| **Initial assessment** | Customer OS configuration (a dnf exclude blocks a required library), not an Illumio product fault |
| **Next action** | Remove the exclude, install `libnfnetlink`, re-pair. No escalation expected. |

Copy **exact** error text and versions, not a summary like "the install broke". Exact text lets the next engineer, or Illumio Support, search for it, and saves asking the customer the same questions again.

</details>

---

**4) Assign**

What kind of case is this: VEN installation, pairing or activation? Is it a break/fix issue or a configuration problem on the customer's side?

---

**5) Support**

- Check the error against Illumio's public **VEN OS Support and Package Dependencies** page: https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html
- Find what is stopping dnf. dnf's settings are in `/etc/dnf/dnf.conf`:

```run
cat /etc/dnf/dnf.conf
```

- Remove the `exclude=` line for `libnfnetlink`, then install the package with `dnf install libnfnetlink`.
- Re-run the pairing script, then confirm the VEN is **Online**.
- Generate a support report on lnx-02, as in L1 Part 3, and check it was created.
- In **Support Pages**, open **INC-1001**, add your notes and set its status to **Resolved**.

---

**6) Escalate?**

Would this case need Illumio Support? What would the escalation package have contained if the fix hadn't worked?

**Finish:** in **Support Pages**, open **INC-1001** and click **Check my fix**. It checks that lnx-02 has the library, the VEN is online, a support report exists, and the ticket has notes and is **Resolved**.

---

📘 L1 - Part 5: Break it yourself (if time allows)
==========

Make four common faults yourself, see exactly what each one looks like, then fix it. When a customer reports one of these, you'll recognise it.

| # | Test | Host | What you break | The sign to remember |
|---|---|---|---|---|
| 1 | **DNS failure** | win-02 | The PCE name points at the wrong address | **Wrong** address, connection times out |
| 2 | **Stopped VEN** | win-02 | The VEN services are stopped | `agent.goodbye` event, Online for ~15 min |
| 3 | **Network block** | lnx-02 | The PCE's addresses are unreachable | **Right** address, connection fails |
| 4 | **Wrong clock** | lnx-02 | The clock jumps 3 years ahead | `certificate has expired` |

**Before you start**

- **Pair win-02:** copy the **Windows** pairing script from `Support-DB`, run it in the **win-02** tab, and check win-02 shows **Online** in **Workloads**. (lnx-02 was paired in Part 4.)
- **Find your PCE name** in **CloudCLI**. You'll type it into each test:

```run
echo ${AUTOACCOUNT_PCE_FQDN%%:*}
```

> [!NOTE]
> In the Windows tabs, **Ctrl+C** doesn't clear the line: it adds stray characters (`╚`) to your command. Use **Esc** or **Backspace** instead.

---

### Test 1: DNS failure (win-02)

*Customer: "The server can't reach the Illumio Console."* Here the cause is DNS: the PCE name resolves to the wrong address. Work in the **win-02** tab.

**1) Set your PCE name** (replace `<PCE>`):

```
$P = "<PCE>"
```

**2) Check the normal state.** The PCE's real address, and **TcpTestSucceeded True**:

```run
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**3) Break it.** Add a line to the hosts file that points the PCE name at `192.0.2.10`, an address reserved for documentation that never answers:

```run
$h = "$env:SystemRoot\System32\drivers\etc\hosts"
Add-Content -Path $h -Value "`r`n192.0.2.10`t$P" -Encoding ascii
Clear-DnsClientCache
```

**4) Look at it.** Test the connection again (it takes about 20 seconds):

```run
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**RemoteAddress** is now **192.0.2.10**, the wrong address, and **TcpTestSucceeded** is **False**.

Check the VEN itself:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

Every service is still **Running**, and `Agent State: illuminated` (the VEN's name for Visibility Only). The VEN is healthy; it just can't reach the PCE.

Read the VEN logs:

```run
Select-String -Path C:\ProgramData\Illumio\log\*.log -Pattern 'connect|heartbeat|Timeout' | Select-Object -Last 10
```

You'll see `DIRECT connection failed`, `Timeout was reached` and `Failed to PUT .../heartbeat (internal error 28)`. Error 28 means the connection **timed out**. Only look at lines from after you broke DNS: older, unrelated errors (such as an HTTP 400) may be there too.

**5) Watch the Console.** About 5 minutes later, win-02 shows **Offline** in **Workloads**. That's only because this lab sets the offline timer to 5 minutes; with the default (1 hour), it would stay **Online** for up to an hour.

**6) Fix it and prove it.** Remove the line, then test again. You should see the real address and **True**:

```run
(Get-Content $h) | Where-Object { $_ -notmatch '192.0.2.10' } | Set-Content $h -Encoding ascii
Clear-DnsClientCache
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

The Console stays **Offline** until the VEN next makes contact, which can take up to 5 minutes. Restart the VEN to bring it back now, then refresh **Workloads** after about a minute:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' restart
```

> [!IMPORTANT]
> **Remember:** the logs only say *timed out*, never *DNS*. What proves DNS is the **wrong address** in `Test-NetConnection`. And *"fixed, but the Console still says Offline"* is a common follow-up ticket: check that the VEN can reach the PCE, restart it, and give it a minute.

---

### Test 2: Stopped VEN (win-02)

*Customer: "We stopped the VEN, but the Console still shows it Online."* Work in the **win-02** tab.

**1) Break it.** Stop the VEN:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' stop
```

**2) Look at it on the workload:**

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

```run
Get-Service ven*
```

All four services show **Stopped**, but still **Enabled**, so they would start again after a reboot. `Agent State: illuminated` is still shown: it's the last mode the VEN recorded, **not** a health check. A customer who pastes "Agent State: illuminated" hasn't proved the VEN is running. Read the service lines.

**3) Look at it in the Console.** Open **Troubleshoot → Events**. There's an **`agent.goodbye`** event, *Workload shutdown*, generated by win-02 when you stopped it. A stopped VEN tells the PCE it's going.

**4) Wait for Offline.** On **Workloads**, win-02 still shows **Online**, and stays that way for about **15 minutes**. A VEN that says goodbye might just be rebooting, so the PCE waits for the **Decommission and IP Cleanup Timer** (15 minutes by default; this lab doesn't change it). **Do Test 3 while you wait**, then come back and check win-02 shows **Offline**.

**5) Fix it.** Start the VEN. win-02 shows **Online** again within about a minute:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' start
```

> [!IMPORTANT]
> **Remember:** two different timers decide when the Console shows **Offline**:
>
> | How the VEN goes quiet | Timer | In this lab |
> |---|---|---|
> | It can't reach the PCE (Tests 1 and 3): heartbeats just stop | Disconnect and Quarantine | about 5 min (lab setting; the default is 1 hour) |
> | It's stopped or shut down (Test 2): it sends `agent.goodbye` | Decommission and IP Cleanup | about 15 min (default) |
>
> Events generated by **System**, such as *VEN missed a few heartbeats*, can list many VENs at once. Open the event and look for your hostname.

---

### Test 3: Network block (lnx-02)

*Customer: "The server can't reach the Illumio Console, and we've checked DNS."* Here something on the network path, such as a firewall or proxy, stops the VEN reaching the PCE. Work in the **lnx-02** tab.

> [!NOTE]
> **Why not just add a firewall rule on lnx-02?** Because **the VEN owns the host firewall**. On Linux, its nftables table is `ILO-FILTER` (the name flips to `ILO-FILTER-X` and back as the VEN builds a new copy and swaps it in), and every swap **removes any table the VEN didn't create**. A rule you add yourself is gone within seconds. If a customer says "my own firewall rules keep disappearing" on a VEN-managed host, this is why. So this test blocks the PCE with **routes**, which the VEN doesn't manage.

**1) Set your PCE name** (replace `<PCE>`):

```
P=<PCE>
```

**2) Check the normal state.** The VEN talks to two names, the PCE and its event server `event-<PCE>`. List their addresses, then test the connection. It should say **OPEN**:

```run
getent ahostsv4 $P event-$P | awk '{print $1}' | sort -u
```

```run
timeout 5 bash -c "</dev/tcp/$P/443" && echo OPEN || echo BLOCKED
```

**3) Break it.** Send every one of those addresses to a blackhole, then list the new routes:

```run
for ip in $(getent ahostsv4 $P event-$P | awk '{print $1}' | sort -u); do ip route add blackhole $ip; done
ip route show type blackhole
```

**4) Look at it:**

```run
getent hosts $P
```

DNS still gives the PCE's **real** addresses: DNS is fine.

```run
timeout 5 bash -c "</dev/tcp/$P/443" && echo OPEN || echo BLOCKED
```

It fails straight away (`connect: Invalid argument`) and says **BLOCKED**.

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

It says **Failed connectivity test with PCE**.

```run
grep -E "connect|heartbeat|Timeout|error" /opt/illumio_ven_data/log/agentmgr.log | tail -5
```

**5) Watch the Console.** About 5 minutes later, lnx-02 shows **Offline**. No goodbye was sent, so it's the Disconnect and Quarantine timer, as in Test 1.

**6) Fix it and prove it.** Remove the routes, test again (**OPEN**), then restart the VEN to bring it back Online now:

```run
ip route flush type blackhole
timeout 5 bash -c "</dev/tcp/$P/443" && echo OPEN || echo BLOCKED
```

```run
/opt/illumio_ven/illumio-ven-ctl restart
```

> [!IMPORTANT]
> **Remember:** **right address, no connection = network or firewall.** **Wrong address = DNS** (Test 1). The VEN logs look much the same for both, so always check the address.

---

### Test 4: Wrong clock (lnx-02)

*Customer: "The VEN says the PCE's certificate has expired."* The network and DNS are fine, but lnx-02's clock is wrong. Work in the **lnx-02** tab (if you opened a new terminal, set `P=<PCE>` again).

**1) Check the normal state.** Today's date, and `Verify return code: 0 (ok)`:

```run
date
```

```run
openssl s_client -connect $P:443 -servername $P </dev/null 2>&1 | grep -i verify
```

**2) Break it.** Stop time sync, then move the clock 3 years ahead:

```run
systemctl stop chronyd
date -s "+3 years"
```

**3) Look at it:**

```run
openssl s_client -connect $P:443 -servername $P </dev/null 2>&1 | grep -i verify
```

It now says **`Verify return code: 10 (certificate has expired)`**. The certificate hasn't changed; lnx-02 just thinks it's 3 years later.

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

**Failed connectivity test with PCE**: the same as Test 3. The test tells you *that* it's broken, not *why*.

Restart the VEN so it connects now, then read its log:

```run
/opt/illumio_ven/illumio-ven-ctl restart
```

```run
grep -iE "certif|ssl|tls|expired" /opt/illumio_ven_data/log/platform.log | tail -5
```

The log says why: `SSL handshake did not complete successfully; error = certificate has expired (10)`. The log's timestamps are in the **wrong year** too, a clue in itself.

**4) Fix it and prove it.** Start time sync, correct the clock, and check the date is back to today:

```run
systemctl start chronyd
chronyc makestep
date
```

If the date isn't back to today, wait 10 seconds and run `chronyc makestep` again. Then restart the VEN:

```run
/opt/illumio_ven/illumio-ven-ctl restart
```

> [!IMPORTANT]
> **Remember:** **always check `date`** when you see certificate errors. A wrong clock is far more common than a really expired PCE certificate.

---

**Summary: telling the four apart**

| Test | Address from DNS | Connection to 443 | VEN services | Key evidence |
|---|---|---|---|---|
| 1 DNS failure | **Wrong** | Times out | Running | `Test-NetConnection` address |
| 2 Stopped VEN | Right | Works | **Stopped** | `agent.goodbye` in Events |
| 3 Network block | Right | **Fails** | Running | connection test fails, DNS fine |
| 4 Wrong clock | Right | Connects, but the certificate check fails | Running | `certificate has expired`, wrong `date` |

---

📗 L2 - Part 1: PLAN Sprint, Full enforcement and labels
==========

Day 2 is a fresh lab.

**1) Rebuild the baseline**

Rebuild what L1 Part 1 made, quickly (skip the Map check). Both pairing profiles use **Visibility Only**, so every workload starts in Visibility Only:

1. Pair **lnx-01** (`Support-Web`) and **win-01** (`Support-DB`), as in L1 Part 1 steps 1-2.
2. Create `Support-Lab-Policy` with the **Deny Rule**, then **Provision** (L1 Part 1 step 3).
3. Set **lnx-01** and **win-01** to **Selective** (L1 Part 1 step 4).
4. Pair **lnx-02** (`Support-Web`) and **win-02** (`Support-DB`), and **leave them in Visibility Only**.

> [!NOTE]
> lnx-02 and win-02 are the break/fix workloads for today's tickets. Keeping them in Visibility Only means policy can't block anything on them, so the fault each ticket adds is the only thing wrong.

```run
check-baseline l2
```

---

**2) Full enforcement**

In **Full**, a workload only allows traffic that an Allow Rule permits. Add **Allow Rules** to `Support-Lab-Policy`:

- Role `Web` → Role `db`, TCP 22 (the app's database check)
- Role `Web` → Role `Web`, TCP 8080 (lnx-02 browsing lnx-01's web page)

> [!NOTE]
> **Management access.** In Full, anything without an Allow Rule is blocked, and that includes the tools you use to manage the workload. In this lab, a ruleset named **`Instruqt Lab Access - do not change`** is already in place: it allows Instruqt's `sandbox-agent` (TCP 15778-15779), which serves your terminal tabs, so you can't lock yourself out. On a customer's system there is no such rule: they must allow their own management path (SSH, RDP, monitoring agents) **before** moving a workload to Full. To find what a workload needs, run `ss -tlnp` and `ss -tnp state established` (Linux) or `netstat -ano` (Windows) on it, and check **Explore → Traffic** for its flows.

**Provision**, then set **lnx-01** to **Full**. Wait for its **Policy Sync** to show **Active**, then check that the app still works:

```run
tail -5 /var/log/app-check.log
```

Then run on **lnx-01**:

```run
/opt/illumio_ven/illumio-ven-ctl status
```

The last line shows the mode from the workload's side: **`Agent state: enforced`** in Selective or Full, **`illuminated`** in Visibility Only.

```run
/opt/illumio_ven/illumio-ven-ctl --help
/opt/illumio_ven/illumio-ven-ctl check-env
```

In the `check-env` output, note the **PCE fully qualified domain name**, the **PCE port** (443) and the **Trusted root CA bundle file**. The VEN needs all three to reach the PCE, and the tickets in Part 2 and Part 3 break exactly these: the name, the port, and the certificate check.

---

**3) Ticket: a mislabelled workload**

```run
scenario start T5
```

Work it with CASE:

- **Impact:** on **lnx-01**, `tail -5 /var/log/app-check.log`: when did the database check start to **FAIL**? Then confirm it in **Explore → Traffic**: lnx-01 → win-01 on TCP 22 is now **Blocked**, and so is lnx-02 → lnx-01 on TCP 8080 (the web page). Two things broke, and nobody touched the policy.
- **What changed:** open lnx-01 under **Servers and Endpoints → Workloads** and compare its **labels** with the scope of `Support-Lab-Policy`. Check its **Policy Last Applied** time against the first failure.
- **Fix** it in the Console: open **lnx-01** under **Servers and Endpoints → Workloads**, click **Edit**, and set its labels back to exactly these (the same as its `Support-Web` pairing profile):

  | Label | Value |
  |---|---|
  | Role | **Web** |
  | Application | **support** |
  | Environment | **Production** |
  | Location | **lab** |

  Pick the existing labels from the list: don't create new ones. **Save**. A label change is applied straight away: there is nothing to provision.
- **Document** it: in **Support Pages**, open **INC-2005**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

> [!IMPORTANT]
> Don't use the Map's **groups** to check labels: they can take **about 15 minutes** to redraw, so lnx-01 may still sit in its old group. The workload's own page (or its **Summary** when you click it on the Map) always shows its **current** labels.
>
> With its new labels, no rule in `Support-Lab-Policy` covers lnx-01, and it's in Full, so all its traffic is blocked. Your **lnx-01** tab keeps working only because of the lab's `Instruqt Lab Access` ruleset. On a real system, the customer would have lost their management access too.


---

📗 L2 - Part 2: VEN-to-PCE communication
==========

To talk to the PCE, a VEN needs three things, **in this order**:

| Step | What the VEN needs | How you check it |
|---|---|---|
| 1 | **Name:** the PCE name resolves to the PCE's real address | Linux `getent hosts` / Windows `Resolve-DnsName` |
| 2 | **Port:** it can connect to that address on **TCP 443** | Linux `nc -zv` / Windows `Test-NetConnection` |
| 3 | **Certificate:** it trusts the PCE's certificate | `openssl s_client` (Part 3) |

Each of the two tickets below breaks one of these steps. Work through them **one at a time**, in the order shown. Check the steps in order, and the first one that fails is your cause.

**Before you start**

- lnx-02 and win-02 must be paired and **Online** (Part 1, step 1).
- **Find your PCE name** in **CloudCLI**. You'll type it into both tickets:

```run
echo ${AUTOACCOUNT_PCE_FQDN%%:*}
```

> [!NOTE]
> In the Windows tabs, **Ctrl+C** doesn't clear the line: it adds stray characters (`╚`) to your command. Use **Esc** or **Backspace** instead.

---

### Ticket INC-2001 (lnx-02): name resolution

*Customer: "lnx-02 stopped talking to the Illumio Console after last night's change window."*

**1) Start the ticket** (CloudCLI):

```run
scenario start T1
```

Now work in the **lnx-02** tab.

**2) Ask the VEN.** First, is the VEN itself running?

```run
/opt/illumio_ven/illumio-ven-ctl status
```

All the services are **running**. So the VEN is healthy, and the problem is the path to the PCE. Ask the VEN to test that path:

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

It **fails** to reach the PCE.

> [!TIP]
> **Clue:** a running VEN that can't reach the PCE means one of the three steps above is broken. Start with step 1, the name.

**3) Step 1: the name.** Set your PCE name (replace `<PCE>`), then ask the system what address it uses:

```
P=<PCE>
```

```run
getent hosts $P
```

Note the address. Now ask the DNS server directly:

```run
nslookup $P
```

> [!TIP]
> **Clue:** compare the two answers. `getent` shows what the system and the VEN really use. `nslookup` asks the DNS server and **skips** local overrides. DNS gives the PCE's real addresses, but the system uses **192.0.2.10**. When they disagree, something **on this workload** is overriding DNS. On Linux, the first place to look is `/etc/hosts`.

**4) Find the override:**

```run
grep -n "$P" /etc/hosts
```

There's a line pointing the PCE name at `192.0.2.10`, with the comment `# legacy-proxy`. That matches the ticket: someone added it in "last night's change window".

**5) Confirm the effect.** Step 2 (the port) fails too, because the VEN is knocking on the wrong address:

```run
nc -zv -w 5 $P 443
```

It tries `192.0.2.10` and **times out**. Now look at what the VEN logged:

```run
grep -hiE 'connect|heartbeat|timeout' /opt/illumio_ven_data/log/*.log | tail -10
```

> [!TIP]
> **Clue:** the logs say the connection **failed** or **timed out**. They never say *DNS*. The wrong address from `getent` is what proves the cause. Copy one log line and the `getent` result into your notes as evidence.

**6) Fix it.** Remove the bad line, then check the name again. You should now see a real PCE address, not 192.0.2.10:

```run
sed -i '/legacy-proxy/d' /etc/hosts
getent hosts $P
```

**7) Prove it.** The port now connects, and the VEN's own test passes:

```run
nc -zv -w 5 $P 443
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

The Console may still show lnx-02 **Offline**: the VEN only reconnects on its next try. Restart it to reconnect now, then refresh **Servers and Endpoints → Workloads** after about a minute:

```run
/opt/illumio_ven/illumio-ven-ctl restart
```

**8) Finish:** in **Support Pages**, open **INC-2001**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

> [!IMPORTANT]
> **Remember:** "DNS gives the right address, `getent` gives the wrong one" means a **local override**: the hosts file (Linux `/etc/hosts`, Windows `C:\Windows\System32\drivers\etc\hosts`).

---

### Ticket INC-2002 (win-02): TCP 443 blocked

*Customer: "Our Windows server win-02 shows offline in the Console. Nothing changed on our side."*

**1) Start the ticket** (CloudCLI):

```run
scenario start T2
```

Now work in the **win-02** tab. Watch **Workloads**: win-02 goes **Offline** after about 5 minutes (this lab's offline timer).

**2) Ask the VEN:**

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

All the services are **Running**, so this isn't a stopped VEN (L1 Part 5, Test 2). The problem is the path to the PCE.

**3) Step 1: the name.** Set your PCE name (replace `<PCE>`), then resolve it:

```
$P = "<PCE>"
```

```run
Resolve-DnsName $P -Type A | Format-Table Name,IPAddress
```

You get the PCE's **real** addresses. Check the hosts file too:

```run
Select-String -Path "$env:SystemRoot\System32\drivers\etc\hosts" -Pattern $P
```

Nothing. So the name is fine: **not** the INC-2001 fault. Move on to step 2.

**4) Step 2: the port:**

```run
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**RemoteAddress** is the **right** address, but **TcpTestSucceeded** is **False**.

> [!TIP]
> **Clue:** right address, but the port is blocked. Something is filtering the traffic: a network firewall, or a firewall **on the workload itself**. Check the workload first, because that's the part you can see.

**5) Look for a blocking rule.** List the enabled outbound rules that **block** traffic:

```run
Get-NetFirewallRule -Direction Outbound -Action Block -Enabled True | Format-Table DisplayName,Enabled,Action
```

There's one: **Corp Egress Policy 0421**. See what it blocks:

```run
Get-NetFirewallRule -DisplayName 'Corp Egress Policy 0421' | Get-NetFirewallPortFilter | Format-Table Protocol,RemotePort
```

**TCP 443**: every outbound HTTPS connection, including to the PCE.

> [!TIP]
> **Clue:** "Nothing changed on our side" is very common. The rule's name suggests a **corporate policy**, so another team (security or a GPO) probably pushed it. On a real ticket, don't just delete it: tell the customer which rule blocks the VEN, and ask them to allow TCP 443 to the PCE. That's the **Assign** step of CASE: the fix belongs to the customer.

**6) Fix it.** In this lab you can remove the rule yourself, then test again. You should see **TcpTestSucceeded True**:

```run
Remove-NetFirewallRule -DisplayName 'Corp Egress Policy 0421'
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**7) Prove it.** Restart the VEN so it reconnects now, then refresh **Workloads** after about a minute:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' restart
```

**8) Finish:** in **Support Pages**, open **INC-2002**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

> [!IMPORTANT]
> **Remember:** **right** address but port 443 **blocked** means a firewall, not DNS. Check the workload's own firewall first, then ask the customer about network firewalls and proxies between it and the PCE.

**Telling the two apart**

| Ticket | Step 1: name | Step 2: port 443 | Cause | Who fixes it |
|---|---|---|---|---|
| INC-2001 | **Wrong** address (192.0.2.10) | Times out | Hosts file override | Customer (their change) |
| INC-2002 | Right address | **Blocked** | Outbound firewall rule | Customer (their policy) |

---


📗 L2 - Part 3: Logs and support reports
==========

Two more tickets. This time the logs lead you there.

```run
scenario start T3
```

On the affected workload:

```run
ls -la /opt/illumio_ven_data/log/
```
```run
grep -E "ERROR|WARN" /opt/illumio_ven_data/log/platform.log | tail -20
grep -E "ERROR|WARN" /opt/illumio_ven_data/log/agentmgr.log | tail -20
```

On Windows the logs are in `C:\ProgramData\Illumio\log`.

- Correlate the log timestamps with the ticket. What's the first error after things broke?
- Generate a support report, as in L1 Part 3, and check it was created.
- Add the important log lines to the ticket's notes in **Support Pages**.

**Finish:** in **Support Pages**, open **INC-2003**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

**Then the next ticket, INC-2004 (lnx-02):**

```run
scenario start T4
```

**Finish:** in **Support Pages**, open **INC-2004**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

---

📗 L2 - Part 4: Troubleshooting datacenter policy
==========

Is it policy, or is it the product?

```run
scenario start T6
```

- **Explore → Traffic**: Destination `win-01`, Service RDP. What's the Policy Decision, and how did it change?
- **Workload status:** check win-01's enforcement mode and policy sync state.
- **Policy Check:** check lnx-02 → win-01 on TCP 3389. Which rule should apply?
- **Decision:** is this a configuration problem the partner fixes, or a product issue for Illumio Support?

**Finish:** in **Support Pages**, open **INC-2006**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

---

📗 L2 - Part 5: Build and escalate a complete case
==========

Your instructor gives you one more ticket. Run it with `scenario start <name>` and work it **on your own**, from Capture to Escalate:

1. **Capture** the customer report, environment, scope, impact and timeline.
2. **Assign** the case type and pick the matching evidence.
3. **Support** it: commands, log lines, a support report, and screenshots or a HAR file if the Console is involved.
4. **Escalate**: write the problem summary and decide on the escalation path.

Write it up in that ticket's notes in **Support Pages**, then click **Download my cases** and review it with your instructor.

---

🛠️ Advanced
===

> [!WARNING]
> These commands are only for use in troubleshooting, if required by the instructor.

Using the CloudCLI tab

To show all the lab's credentials:

```run
. /root/.pce-sa-key
echo "PCE:                  $AUTOACCOUNT_PCE_FQDN"
echo "Org ID:               $AUTOACCOUNT_ORG_ID"
echo "API key:              api_$AUTOACCOUNT_APIKEY_ID"
echo "API secret:           $AUTOACCOUNT_APIKEY_SECRET"
echo "Service-account key:  $SA_KEY_USER (role $SA_ROLE)"
echo "Service-account secret: $SA_KEY_SECRET"
```

To test SSH from CloudCLI to all four workloads (the `scenario` tool needs it). While lnx-01 is in **Full**, `lnx-01: SSH FAILED` is expected: no rule allows SSH to it.

```run
vm-ssh-test
```

If `vm-ssh-test` says a Windows VM failed, check the boot log `C:\l1l2-setup.log` in that VM's tab, then reset the key file's permissions by hand (Windows' SSH server ignores the file if more than SYSTEM and Administrators can read it):

```run
icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant Administrators:F /grant SYSTEM:F
```

To undo a ticket's fault: `scenario reset <name>` (`scenario list` shows the names).
