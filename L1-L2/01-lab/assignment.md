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
> **Management access.** In Full, anything without an Allow Rule is blocked, and that includes the tools you use to manage the workload. In this lab, a ruleset named **`Instruqt Lab Access - do not change`** is already in place: it allows Instruqt's `sandbox-agent` (TCP 15778-15779), which serves your terminal tabs, into every workload.
>
> That ruleset covers only the tab's **incoming** connections. The agent also keeps an **outgoing** connection to Instruqt (TCP 443), which Full blocks if it ever has to reconnect. **If a tab stops responding while its workload is in Full** (for example after the lab is left idle), set that workload to **Selective** in the Console. The tab comes back within about a minute; then set it back to Full.
>
> On a customer's system there is no such rule: they must allow their own management path (SSH, RDP, monitoring agents) **before** moving a workload to Full. To find what a workload needs, run `ss -tlnp` and `ss -tnp state established` (Linux) or `netstat -ano` (Windows) on it, and check **Explore → Traffic** for its flows.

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

**3) Ticket INC-2005 (lnx-01): the app has stopped working**

*Customer: "Our web server lnx-01 suddenly can't reach its database. Nobody changed the policy, and nothing was provisioned."*

```run
scenario start T5
```

**What you know:** lnx-01 is in **Full**. It was working a minute ago. Nobody provisioned a policy change.

**Your task:** find what changed, put it right, prove the app works again, then finish the ticket.

**Clues** (use as few as you can):
1. In Full, traffic is only allowed if an Allow Rule covers it. What decides which rules cover a workload?
2. Rules select workloads by their **labels**. Compare lnx-01's labels with the **scope** of `Support-Lab-Policy`.
3. Don't trust the Map's **groups**: they can take **15 minutes or more** to redraw after a label change. Click **lnx-01** on the Map and check **Summary → Label Assignment**, or open it under **Servers and Endpoints → Workloads**: both show its **current** labels.

**Useful:**
- `tail -5 /var/log/app-check.log` (in the **lnx-01** tab): the app's own check, every 30 seconds
- **Explore → Traffic**: which flows are Allowed or Blocked
- **Servers and Endpoints → Workloads → lnx-01**: its labels, enforcement and Policy Last Applied

**Finish:** in **Support Pages**, open **INC-2005**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

**a) Impact.** On **lnx-01**, see when the database check started to fail:

```run
tail -5 /var/log/app-check.log
```

Confirm it in **Explore → Traffic**: lnx-01 → win-01 on TCP 22 is now **Blocked**, and so is lnx-02 → lnx-01 on TCP 8080 (the web page). Two things broke, and nobody touched the policy.

**b) What changed.** Open **Servers and Endpoints → Workloads → lnx-01**. Its labels are now Role **db** and Environment **Development**. (On the Map, lnx-01 may still sit in its old Web / Production group for 15 minutes or more, but click it and its **Summary → Label Assignment** already shows **db** and **Development**.) `Support-Lab-Policy` is scoped to support / **Production** / lab, so none of its rules cover lnx-01 any more, and in Full everything without a rule is blocked. Its **Policy Last Applied** time matches the first FAIL in the log.

**c) Fix.** On lnx-01's page click **Edit**, and set its labels back to exactly these (the same as its `Support-Web` pairing profile):

| Label | Value |
|---|---|
| Role | **Web** |
| Application | **support** |
| Environment | **Production** |
| Location | **lab** |

Pick the existing labels from the list: don't create new ones. **Save**. A label change is applied straight away: there is nothing to provision.

**d) Prove it.** Within a minute, the log shows **OK** again:

```run
tail -3 /var/log/app-check.log
```

> [!IMPORTANT]
> **Remember:** labels are part of the policy. Changing a workload's labels can remove every rule that applied to it, without anyone touching the policy. Your **lnx-01** tab kept working only because of the lab's `Instruqt Lab Access` ruleset: on a real system, the customer would have lost their management access too.

</details>

---


📗 L2 - Part 2: VEN-to-PCE communication
==========

To talk to the PCE, a VEN needs three things, **in this order**:

| Step | What the VEN needs | How you check it |
|---|---|---|
| 1 | **Name:** the PCE name resolves to the PCE's real address | Linux `getent hosts` / Windows `Resolve-DnsName` |
| 2 | **Port:** it can connect to that address on **TCP 443** | Linux `nc -zv` / Windows `Test-NetConnection` |
| 3 | **Certificate:** it trusts the PCE's certificate | `openssl s_client` (Part 3) |

Each ticket below breaks one of these. Check the steps in order: the first one that fails is your cause.

**Before you start**

- lnx-02 and win-02 must be paired and **Online** (Part 1, step 1).
- **Find your PCE name** in **CloudCLI**. You'll type it into each ticket:

```run
echo ${AUTOACCOUNT_PCE_FQDN%%:*}
```

- **Start both tickets now.** They break different workloads (lnx-02 and win-02), so they don't interfere, and both show **Offline** in the Console after about 5 minutes. Then work them **one at a time**:

```run
scenario start T1
scenario start T2
```

> [!NOTE]
> In the Windows tabs, **Ctrl+C** doesn't clear the line: it adds stray characters (`╚`) to your command. Use **Esc** or **Backspace** instead.

---

### Ticket INC-2001 (lnx-02)

*Customer: "lnx-02 stopped talking to the Illumio Console after last night's change window."*

*(Already started above with `scenario start T1`.)*

**What you know:** lnx-02 was Online before the change window. Within about 5 minutes the Console shows it **Offline** (this lab's offline timer).

**Your task:** find which of the three steps is broken and why, fix it, prove the VEN reconnects, then finish the ticket.

**Clues** (use as few as you can):
1. Is the VEN itself running? If it is, the problem is the path to the PCE.
2. Ask the DNS server which address it gives for the PCE. Then look at lnx-02's own **hosts file**: does it list the PCE too?
3. Linux checks the hosts file **before** DNS. If the hosts file gives the PCE a different address, that's the one the VEN uses.

**Useful** (in the **lnx-02** tab). Replace `<PCE name>` with your PCE name (from **Before you start**, e.g. `partner100.illum.io`).
- `/opt/illumio_ven/illumio-ven-ctl status`: are the VEN's services running?
- `/opt/illumio_ven/illumio-ven-ctl connectivity-test`: can the VEN reach the PCE? (can take about 2 minutes)
- `nslookup <PCE name>`: the addresses the **DNS server** gives
- `cat /etc/hosts`: names lnx-02 looks up locally, **before** asking DNS
- `nc -zv -w 5 <PCE name> 443`: does TCP 443 connect?
- `ls /opt/illumio_ven_data/log/`: the VEN's log files

**Finish:** in **Support Pages**, open **INC-2001**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-02** tab.

**a) Ask the VEN.** The services are all **running**, but the connectivity test **fails**: the VEN is healthy, the path is broken. (`check-env` passes too: it only checks the VEN's own configuration, such as the PCE **name** and port, and never connects to the PCE. Only `connectivity-test` tests the path.)

`connectivity-test` can take **about 2 minutes** before it prints `Failed connectivity test with PCE.` That's a clue too: it's waiting for answers that never come (**time-outs**). A fast failure, such as *connection refused*, would mean something answered and said no.

```run
/opt/illumio_ven/illumio-ven-ctl status
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

**b) Step 1, the name.** Put the PCE name in `P`, read from the VEN's own configuration (the same line `check-env` showed):

```run
P=$(/opt/illumio_ven/illumio-ven-ctl check-env | awk '/PCE fully qualified/ {print $NF}'); echo "PCE name: $P"
```

You should see `PCE name:` followed by your PCE name. If it's blank, type it yourself: `P=<PCE name>`.

Ask the **DNS server**:

```run
nslookup ${P:?set P first}
```

Ignore the `Server:` / `Address: ...#53` lines at the top: that's the DNS server you asked. The answer is under **Non-authoritative answer**: the PCE name is an alias for a Cloudflare name, and the **`Address:`** lines under it are the PCE's **real** addresses. Note them.

**c) The hosts file.** Linux checks this file **before** DNS:

```run
cat /etc/hosts
```

Look for your PCE name: the last line points it at **`192.0.2.10`**, with the comment `# legacy-proxy` (added in "last night's change window"). That's **not** one of the addresses DNS gave.

**Compare them side by side**, plus the address lnx-02 actually uses:

```run
echo "DNS server says:   $(nslookup $P | awk '/^Address/ && !/#/ {print $2}' | xargs)"
echo "Hosts file says:   $(awk -v p="$P" '$2==p {print $1}' /etc/hosts)"
echo "lnx-02 connects to: $(getent hosts $P | awk '{print $1}')"
```

DNS and the hosts file **disagree**, and lnx-02 connects to the **hosts file's** address, `192.0.2.10`, where nothing answers. That's the fault: DNS is working, but a local entry overrides it.

**d) Evidence.** The port test times out (`Ncat: TIMEOUT.`), because it tries the wrong address:

```run
nc -zv -w 5 $P 443
```

The VEN's most recent errors and warnings, from all its logs, in time order:

```run
grep -hE 'ERROR|WARNING' /opt/illumio_ven_data/log/*.log | sort | tail -5
```

Look for `Connection timed out after 60002 milliseconds` and `ConnMgr: DIRECT connection failed`: the VEN keeps trying to reach the PCE and getting no answer. The logs say *failed* or *timed out*, never *DNS*. The hosts file line is what proves the cause. The hosts file line, the side-by-side comparison and one log line would be useful information to add to the support ticket.

**e) Fix it.** Remove the line, then check it's gone:

```run
sed -i '/legacy-proxy/d' /etc/hosts
cat /etc/hosts
```

**f) Prove it.** The port connects and the VEN's test passes. Then restart the VEN so it reconnects now:

```run
nc -zv -w 5 $P 443
/opt/illumio_ven/illumio-ven-ctl connectivity-test
/opt/illumio_ven/illumio-ven-ctl restart
```

**g) Check the Console.** Open **Servers and Endpoints → Workloads → lnx-02** (refresh the page). Within about a minute of the restart, **Connectivity** shows **Online** and **Last Heartbeat Received** is just now. That's the customer's problem solved, so it's the last thing to confirm before you finish the ticket.

> [!IMPORTANT]
> **Remember:** DNS gives the right address but the workload still connects to the wrong one? Check the **hosts file**, which is read before DNS (Linux `/etc/hosts`, Windows `C:\Windows\System32\drivers\etc\hosts`).

</details>

---

### Ticket INC-2002 (win-02)

*Customer: "Our Windows server win-02 shows offline in the Console. Nothing changed on our side."*

*(Already started above with `scenario start T2`.)*

**What you know:** win-02 goes **Offline** in the Console within about 5 minutes. The customer says nothing changed.

**Your task:** find which of the three steps is broken and why, fix it, prove the VEN reconnects, then finish the ticket.

**Clues** (use as few as you can):
1. Check the steps in order. Is the name right this time?
2. If the name gives the **right** address but the port test fails, something on the path stops the traffic. Start with what you can see: the workload itself. Which way does Windows send traffic to that address?
3. A route for **one single address** (`/32`) beats the default route. "Nothing changed on our side" often means another team changed something.

**Useful** (in the **win-02** tab, PowerShell). Replace `<PCE name>` with your PCE name (from **Before you start**, e.g. `partner100.illum.io`).
- `& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status`: are the VEN's services running?
- `Resolve-DnsName <PCE name>`: the address DNS gives
- `Test-NetConnection <PCE name> -Port 443`: does TCP 443 connect?
- `Find-NetRoute -RemoteIPAddress <address>`: the route Windows uses to reach an address
- `Get-NetRoute -AddressFamily IPv4`: the whole routing table

**Finish:** in **Support Pages**, open **INC-2002**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **win-02** tab.

**a) Ask the VEN.** All the services are **Running**, so this isn't a stopped VEN. The path is the problem.

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

**b) Step 1, the name.** Set your PCE name: replace `<PCE name>` with yours, keeping the quotes (for example `$P = "partner100.illum.io"`):

```
$P = "<PCE name>"
```

```run
Resolve-DnsName $P -Type A | Format-Table Name,IPAddress
Select-String -Path "$env:SystemRoot\System32\drivers\etc\hosts" -Pattern $P
```

The real addresses, and nothing in the hosts file. The name is fine: not the INC-2001 fault.

**c) Step 2, the port:**

```run
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,InterfaceAlias,SourceAddress,TcpTestSucceeded
```

The **right** address, but **TcpTestSucceeded: False**. Look at **InterfaceAlias**: `Loopback Pseudo-Interface 1`, from source `127.0.0.1`. Traffic to a public address should leave through **Ethernet**: Windows is sending it back into the server itself.

> [!NOTE]
> **Why not the Windows Firewall?** On Windows Server the VEN's firewall mode is **Exclusive** by default (no Firewall Coexistence set): once paired, even in Visibility Only, the VEN **disables the Windows Firewall policy** and takes over. The rules are still listed, but none of them is enforced (tested here: a rule blocking all outbound TCP 443 blocked nothing until the VEN was stopped). Only with **Firewall Coexistence** set for the workload's scope do both firewalls enforce, and a block by either wins. So on a VEN host, a firewall rule list doesn't tell you what's blocked: test the connection.

**d) Ask Windows which way it sends the traffic.** For each PCE address, find the route it uses:

```run
Resolve-DnsName $P,"event-$P" -Type A | Where-Object Type -eq A | ForEach-Object { Find-NetRoute -RemoteIPAddress $_.IPAddress | Select-Object -Last 1 } | Format-Table DestinationPrefix,InterfaceAlias,NextHop
```

Normally the answer is the default route, `0.0.0.0/0` on **Ethernet**. Here every PCE address has its own `/32` route on **Loopback Pseudo-Interface 1**: the traffic is sent back into the server itself and never leaves. A single-address route always beats the default route. Someone added these "to nowhere" routes: a routing change by another team, or a script. On a real ticket, don't just delete them: tell the customer which routes break the VEN and ask who added them. That's the **Assign** step of CASE.

**e) Fix it.** In this lab, remove the routes yourself, then test again. You should see **Ethernet** and **TcpTestSucceeded: True**:

```run
Get-NetRoute -AddressFamily IPv4 | Where-Object { $_.InterfaceAlias -like 'Loopback*' -and $_.DestinationPrefix -notmatch '^(127|224|255)\.' } | Remove-NetRoute -Confirm:$false
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,InterfaceAlias,SourceAddress,TcpTestSucceeded
```

**f) Prove it.** Restart the VEN so it reconnects now:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' restart
```

**g) Check the Console.** Open **Servers and Endpoints → Workloads → win-02** (refresh the page). Within about a minute of the restart, **Connectivity** shows **Online** and **Last Heartbeat Received** is just now. That's the customer's problem solved, so it's the last thing to confirm before you finish the ticket.

> [!IMPORTANT]
> **Remember:** **right** address but port 443 **blocked** means the network path, not DNS. On the workload, check its **routes** (`Find-NetRoute`, `route print`); then ask the customer about network firewalls and proxies between it and the PCE. On a VEN host, a Windows Firewall rule list doesn't tell you what's blocked: test the connection.

</details>

---


📗 L2 - Part 3: Logs and support reports
==========

Two more tickets. This time the **logs** lead you to the cause. On Linux the VEN logs are in `/opt/illumio_ven_data/log/` (`platform.log`, `agentmgr.log`); on Windows, in `C:\ProgramData\Illumio\log`.

For each ticket, correlate the log timestamps with the ticket: what's the **first** error after things broke? Generate a support report (as in L1 Part 3) and put the important log lines in your notes.

---

### Ticket INC-2003 (lnx-02)

*Customer: "lnx-02 was restored from an old snapshot this morning and now the VEN can't connect."*

```run
scenario start T3
```

**What you know:** the VEN is installed and was working. Since the restore, it can't connect, and the Console shows lnx-02 **Offline** within about 5 minutes.

**Your task:** find the cause in the logs, fix it, prove the VEN reconnects, then finish the ticket.

**Clues** (use as few as you can):
1. Work the three steps from Part 2: name, port, certificate. Which is the first to fail?
2. If the name and port are fine, test the certificate. Then read `platform.log`: what does it say about the certificate, and what **dates** are on the log lines?
3. A certificate can be valid and still look "expired" to a workload. What does a restored snapshot often get wrong?

**Useful** (in the **lnx-02** tab). Replace `<PCE name>` with your PCE name (from **Before you start**, e.g. `partner100.illum.io`).
- `getent hosts <PCE name>`: step 1, the name
- `nc -zv -w 5 <PCE name> 443`: step 2, the port
- `openssl s_client -connect <PCE name>:443 -servername <PCE name> </dev/null 2>&1 | grep -i verify`: step 3, the certificate
- `grep -iE "certif|ssl|tls|expired" /opt/illumio_ven_data/log/platform.log | tail -5`: certificate errors in the VEN log
- `date` and `timedatectl`: the clock, and whether time sync is on

**Finish:** in **Support Pages**, open **INC-2003**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-02** tab. Put the PCE name in `P`, read from the VEN's own configuration:

```run
P=$(/opt/illumio_ven/illumio-ven-ctl check-env | awk '/PCE fully qualified/ {print $NF}'); echo "PCE name: $P"
```

You should see `PCE name:` followed by your PCE name. If it's blank, type it yourself: `P=<PCE name>`.

**a) Steps 1 and 2 are fine.** The name gives a real PCE address, and the port connects:

```run
getent hosts ${P:?set P first}
nc -zv -w 5 $P 443
```

**b) Step 3, the certificate:**

```run
openssl s_client -connect $P:443 -servername $P </dev/null 2>&1 | grep -i verify
```

`Verify return code: 10 (certificate has expired)`. The PCE's certificate is valid, so look at the other side of the check: the workload's clock.

**c) The logs.** The first certificate error after the restore, and the timestamps on the lines:

```run
grep -iE "certif|ssl|tls|expired" /opt/illumio_ven_data/log/platform.log | tail -5
```

`SSL handshake did not complete successfully; error = certificate has expired (10)`, and the log lines are dated **years in the future**.

**d) The clock:**

```run
date
timedatectl
```

The date is about **3 years ahead**, `System clock synchronized: no`, and `NTP service: inactive`. Time sync was switched off, so the wrong clock was never corrected. To this workload, the PCE's certificate looks expired.

**e) Fix it.** Turn time sync back on, step the clock, and check the date is today. If it isn't yet, wait 10 seconds and run `chronyc makestep` again:

```run
systemctl enable --now chronyd
timedatectl set-ntp true
chronyc makestep
date
```

**f) Prove it.** The certificate check now passes (`Verify return code: 0 (ok)`). Restart the VEN so it reconnects:

```run
openssl s_client -connect $P:443 -servername $P </dev/null 2>&1 | grep -i verify
/opt/illumio_ven/illumio-ven-ctl restart
```

**g) Check the Console.** Open **Servers and Endpoints → Workloads → lnx-02** (refresh the page). Within about a minute of the restart, **Connectivity** shows **Online** and **Last Heartbeat Received** is just now. That's the customer's problem solved, so it's the last thing to confirm before you finish the ticket.

**h) Evidence.** Generate a support report for the ticket:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport
```

> [!IMPORTANT]
> **Remember:** "certificate has expired" when the certificate is fine means **check the clock first**. Restored snapshots, paused VMs and broken NTP are the usual causes. Log timestamps in the future are the giveaway.

</details>

---

### Ticket INC-2004 (lnx-02)

*Customer: "Policy changes aren't reaching lnx-02 any more, and the Console says it's offline."*

```run
scenario start T4
```

**What you know:** this one is slower to show in the Console. lnx-02 stays **Online** for about **15 minutes** before it shows **Offline** (you saw why in L1 Part 5, Test 2). You don't have to wait: start on the workload.

**Your task:** find the cause, fix it so it **stays** fixed after a reboot, prove the VEN is back, then finish the ticket.

**Clues** (use as few as you can):
1. Before checking the path to the PCE, check the VEN itself. Is it running?
2. In **Troubleshoot → Events**, look for an event from lnx-02 saying it was shutting down.
3. The VEN runs as a system service. Starting it fixes it **now**, but will it start again after the next reboot?

**Useful** (in the **lnx-02** tab):
- `/opt/illumio_ven/illumio-ven-ctl status`: are the VEN's services running?
- `systemctl is-enabled illumio-ven`: will the VEN start after a reboot?
- `tail -20 /opt/illumio_ven_data/log/agentmgr.log`: the VEN's most recent log lines
- **Troubleshoot → Events** in the Console

**Finish:** in **Support Pages**, open **INC-2004**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-02** tab.

**a) Is the VEN running?**

```run
/opt/illumio_ven/illumio-ven-ctl status
```

The services are **stopped**. That's why policy can't reach it: there's nothing running to receive it.

**b) The Console.** **Troubleshoot → Events** shows an **`agent.goodbye`** event from lnx-02 (*Workload shutdown*). A stopped VEN tells the PCE it's going, so the PCE waits about 15 minutes before showing it **Offline**.

**c) Will it come back by itself?**

```run
systemctl is-enabled illumio-ven
```

**disabled**: someone stopped the VEN **and** turned off its start at boot. Starting it alone would only fix it until the next reboot.

**d) When did it stop?** The last lines of the log show the shutdown time, for your notes:

```run
tail -20 /opt/illumio_ven_data/log/agentmgr.log
```

**e) Fix it.** Enable it at boot, start it, and check:

```run
systemctl enable illumio-ven
/opt/illumio_ven/illumio-ven-ctl start
/opt/illumio_ven/illumio-ven-ctl status
systemctl is-enabled illumio-ven
```

All services **running**, and **enabled**. Refresh **Workloads**: lnx-02 is **Online** within about a minute.

> [!IMPORTANT]
> **Remember:** always check the VEN is running **before** testing the network. And check it's **enabled** at boot: a VEN that's running but disabled is a ticket waiting for the next reboot.

</details>

---

📗 L2 - Part 4: Troubleshooting datacenter policy
==========

Is it policy, or is it the product?

### Ticket INC-2006 (win-01)

*Customer: "Our security team says RDP to the database server win-01 is blocked by policy, but connections are still getting through."*

```run
scenario start T6
```

**What you know:** the Deny Rule for RDP to `db` is in `Support-Lab-Policy` and was working in Part 1: lnx-02's RDP test said **BLOCKED**.

**Your task:** prove whether RDP really gets through, find out why the rule isn't working, decide whether it's a configuration problem or a product issue for Illumio Support, fix it, then finish the ticket.

**Clues** (use as few as you can):
1. Reproduce it first: test RDP to win-01 from **lnx-02**.
2. Is the rule still there and provisioned? If so, the rule isn't the problem. What decides whether a workload **enforces** its rules?
3. In **Explore → Traffic**, look at the **Policy Decision** for RDP to win-01. How did it change?

**Useful:**
- `timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"` (in the **lnx-02** tab): tests RDP to win-01
- **Segmentation → Policies → Support-Lab-Policy**: is the Deny Rule there and provisioned?
- **Servers and Endpoints → Workloads → win-01**: its enforcement mode
- **Explore → Traffic**: the **Policy Decision** for RDP to win-01

**Finish:** in **Support Pages**, open **INC-2006**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

**a) Reproduce it.** In the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**OPEN**: the customer is right.

**b) The rule.** **Segmentation → Policies → Support-Lab-Policy**: the Deny Rule (Any → db, TCP 3389) is still there, enabled and provisioned. The rule is fine.

**c) The workload.** **Servers and Endpoints → Workloads → win-01**: its enforcement is now **Visibility Only**. In Visibility Only, the VEN reports traffic but enforces **no** rules, not even Deny Rules.

**d) The evidence.** **Explore → Traffic**, Destination `win-01`, Service RDP: the newest flows show **Unenforced Deny**. The rule matches, but nothing enforces it.

**e) Decision.** The product is doing exactly what it was told: this is a **configuration** problem (someone changed win-01's mode), which the partner or customer fixes. No escalation to Illumio Support. Find out who changed it and why, so it doesn't happen again.

**f) Fix it.** Set **win-01** back to **Selective**. Wait for its **Policy Sync** to show **Active**, then test again from **lnx-02**:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**BLOCKED** again.

> [!IMPORTANT]
> **Remember:** "the rule is there but traffic gets through" usually means the **destination isn't enforcing**. Check its enforcement mode and Policy Sync before you suspect the product.

</details>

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
