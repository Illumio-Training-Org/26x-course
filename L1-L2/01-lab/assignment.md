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
        <li>Break and fix VENs: install, DNS, network routes, certificates, services, labels and modes</li>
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

| Workload | OS | Role | Actions |
|---|---|---|---|
| **lnx-01** | Linux | `Web` | Initiates SSH to win-01 every 30 seconds. Receives TCP 8080 from lnx-02 (its web page) |
| **win-01** | Windows | `db` | Receives SSH from lnx-01 and RDP from lnx-02 |
| **lnx-02** | Linux | `Web` | Initiates TCP 8080 to lnx-01 and RDP to win-01 every 60 seconds |
| **win-02** | Windows | `db` | None |

**Tabs.** Each workload has its own terminal tab. **CloudCLI** is the lab's control machine: you start and check tickets there. **Support Pages** holds your case notes.

**Running commands**

- Blocks with a **▶ run** button run in the tab that's open. Plain blocks are for you to copy and paste.
- Run **one command per line**. If you copy several lines, paste them all, then check each one's output.
- `<name>` means *replace it, brackets included*: `scenario start <name>` becomes `scenario start T1`.
- Names are **case-sensitive**: `T1`, not `t1`.
- In the **Windows** tabs, **Ctrl+C** doesn't clear the line: it adds stray characters (`╚`). Use **Esc** or **Backspace**.

**Tickets (in CloudCLI)**

```
scenario list
scenario start <name>
scenario check <name>
```

`list` shows the tickets, `start` breaks something, `check` tells you whether it's fixed. Your instructor can undo one with `scenario reset <name>`. Every ticket is worked through **CASE**: **C**apture, **A**ssign, **S**upport, **E**scalate.

**Support Pages**

Every ticket has a page with the customer's description, a **status**, a **notes** box and a **Check my fix** button. Write your findings there as you work: error text, log lines, versions, the cause and the fix. Notes save as you type, but only last for this lab, so click **Copy all my cases** before you close it and paste them into a document on your own computer.

**SSH: when a tab stops responding**

Some faults cut a workload's tab (a wrong clock, a network outage). The workload is still there: reach it from **CloudCLI** over SSH, which doesn't depend on the tab. The first time, SSH asks whether to trust the host's key: type `yes`.

**Linux** (you log in as root):

```
ssh lnx-02
```

The prompt changes to `root@lnx-02`. Run commands as normal, then type `exit` to go back to CloudCLI.

**Windows** (log in as `instruqt`; there's no root user on Windows, so plain `ssh win-02` asks for a password that doesn't exist):

```
ssh instruqt@win-02
```

No password is needed. If the prompt looks like `C:\Users\instruqt>`, you're in the old Command Prompt: type `powershell` to switch. Type `exit` (twice, if you switched) to go back to CloudCLI.

The same works for `ssh lnx-01` and `ssh instruqt@win-01`, except while lnx-01 is in **Full** (no rule allows SSH to it). Your instructor can test SSH to every workload with `vm-ssh-test`.

**The VEN command line**

On **Linux**:

```
/opt/illumio_ven/illumio-ven-ctl <command>
```

On **Windows** (PowerShell, prompt `PS C:\>`; the `&` runs a program whose path has spaces in it):

```
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' <command>
```

For example `status`, `check-env`, `connectivity-test -v` or `--help`. On Windows, `connectivity-test -v` lists **each** PCE address separately (`[0] 162.159.142.39 204 pass`, `[1] 172.66.2.35 204 pass`), handy when only one address is blocked.

**Day 1 is L1, Day 2 is L2.** Each day starts with a fresh lab, so Day 2 begins by rebuilding the Day 1 baseline.

---

📘 L1 - Part 1: PLAN Sprint
==========

**PLAN**: **P**air, **L**abel, **A**nalyse, e**N**force. Pair the two clean workloads, label them, enforce a Deny Rule, then analyse the result on the Map.

**1) Pair lnx-01 (Web)**

Create the first pairing profile: **Servers & Endpoints → Pairing Profiles → Add**:

- Name: `Support-Web`, Enforcement: **Visibility Only**, Node Type: Server VEN, Initial VEN Version: Current Default
- Labels: Role `Web`, Application `support`, Environment `Production`, Location `lab`. Some of these already exist in the org; create any that don't (**Label Management → Labels → Add**).
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours → **Save → Generate Key**

Copy the **Linux** pairing script and run it in the **lnx-01** tab.

---

**2) Pair win-01 (DB)**

Create the second pairing profile: **Servers & Endpoints → Pairing Profiles → Add**:

- Name: `Support-DB`, Enforcement: **Idle**, Node Type: Server VEN, Initial VEN Version: Current Default
- Labels: Role **`db`**, Application `support`, Environment `Production`, Location `lab`
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours → **Save → Generate Key**

Copy the **Windows** pairing script and run it in the **win-01** tab.

> [!IMPORTANT]
> **Why Idle for Windows?** On Windows Server the VEN runs in **Exclusive** mode by default: as soon as it leaves **Idle**, it switches off the server's own **Windows Firewall** policy (disabled, not deleted) and enforces Illumio policy instead. That happens even in **Visibility Only**. Pairing in Idle is best practice: it gives the customer time to review their existing Windows Firewall rules before the VEN takes over. In this lab there's nothing to review, so move on straight away.

Set **win-01** to **Visibility Only**: **Servers & Endpoints → Workloads → win-01 → Edit**, Enforcement **Visibility Only**, **Save**. An Idle VEN reports no traffic, so do this now or the Map in step 5 stays empty for longer.

**Servers & Endpoints → Workloads**: lnx-01 and win-01 both show **Online**, in **Visibility Only**, with their profile's labels.

---

**3) Create a Deny policy**

**Segmentation → All Policies → Add → Add from Scratch**. Name: `Support-Lab-Policy`, scope: Application `support`, Environment `Production`, Location `lab`.

Click **Add Rule**. It opens with **Override Deny Rule** selected: change it to **Deny Rule**, then choose **Intra-Scope Rule**:

- Source: IP list **Any (0.0.0.0/0 and ::/0)** (so it also covers workloads with no VEN)
- Destination: Role `db`
- Service: `rdp` (TCP 3389), not `S-RDP`

**Save**, then **Provision → Confirm & Provision**.

---

**4) Enforce: Selective**

Selective enforces Deny Rules only, so the app check keeps working while RDP to the DB server is blocked. The Deny Rule is enforced by the **destination**, win-01.

**a) Test RDP before enforcing.** lnx-02 tries RDP to win-01 every minute. Try it yourself in the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It says **OPEN**: the Deny Rule is provisioned, but win-01 is still in Visibility Only, so nothing is enforced.

**b) Change the mode.** Set **lnx-01** and **win-01** to **Selective**.

**c) Wait for the policy to reach win-01.** This takes a couple of minutes. On **Servers & Endpoints → Workloads**, win-01's **Policy Sync** shows **Active (Syncing)**, then back to **Active**, and its **Last Applied Policy** time updates: that's when it started blocking.

**d) Test RDP again** in the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It now says **BLOCKED**. If it still says OPEN, wait a minute and try again. If you don't want to wait, run `check-baseline` in step **e** below to verify that you've configured everything correctly: it checks your labels, enforcement modes and Deny Rule, not the port itself, so it can pass before RDP is blocked.

**e) Check your work** (CloudCLI):

```run
check-baseline
```

---

**5) Verify on the Map**

> [!NOTE]
> Traffic takes **15-30 minutes** to appear after pairing. Workloads show up sooner. If you see no flows yet, carry on with **L1 - Part 2: Workloads and VEN states** (the next section below), then come back here. Check the **Timestamp** at the top right of the Map and click **Run** to refresh.

**Explore → Map**. The Map opens empty:

1. Set **Destination** to Application `support`, then click **Run**.
2. Double-click **lab → Production → support** to open each group until you reach **db**.
3. Click the **db** group (or the Web → db line) and open its **Traffic** tab:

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
  > - **Workloads:** **Servers & Endpoints → Workloads**, search for `win-01`, select the workload, open the **Denied Traffic** tab and click **Run**. It lists the denied RDP connections, including the **source IP** of lnx-02.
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

**Servers & Endpoints → Workloads**. lnx-01 and win-01 are **managed** (they run a VEN). Locate an **unmanaged** workload (no VEN) in the workload list.

Discuss with your instructor where rules are programmed when:

- the VEN is on both sides
- the VEN is only on the source
- the VEN is only on the destination

---

**2) Enforcement modes**

See where you change a workload's mode: in **Servers & Endpoints → Workloads**, tick the box next to **lnx-01** and open the **Enforcement** menu above the list. **Just look, don't change it.** lnx-01 is in **Selective**, so the menu only offers the other three modes.

What each mode does:

- **Idle**: VEN installed, no firewall changes, no traffic reported
- **Visibility Only**: traffic reported, nothing blocked
- **Selective**: only Deny Rules enforced
- **Full**: default deny; only what an Allow Rule permits gets through

---

**3) Connectivity and policy sync states**

On the workload page, find the **Connectivity** state (Online / Offline) and the **Policy Sync** state (Active, Active (Syncing), Staged, Error, Warning, Suspended).

**Settings → Servers & Endpoints → Offline Timers → Server** tab: check that **Disconnect and Quarantine Timer** shows a **Custom timeout** of **5 minutes** (300 seconds, the minimum). If it still says 1 hour, click **Edit → Disconnect and Quarantine Timer → Custom timeout → Wait Time `5` Minutes → Save**.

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

In the Console, lnx-01's **Policy Sync** shows **Suspended** (its Connectivity stays **Online**): its rules are removed and an event is raised (**Settings → Troubleshoot → Events**, then click **Run** once). Suspension is how support takes the VEN's firewall out of the picture during an outage. Now restore it:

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

**b) Check that it's being created.** The report can take a few minutes. In the **lnx-01** tab, click **Run** to see the latest lines of the log:

```run
tail -n 5 /opt/illumio_ven_data/log/report.log
```

**You don't need to wait for it to finish.** Once you've seen that it's running, carry on with step **2** below and come back later. When it's done, the log shows both:

- `Successfully created report`: the report is built
- `successfully sent report`: it has **also been sent to the PCE**

**c) Check the report file.** You can check it's being generated using the following command in the **lnx-01** tab:

```run
ls -l /opt/illumio_ven_data/reports/
```

When the report is finished, you'll see `illumio-agent-report.tgz` with today's time. Each new report replaces the previous one.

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

- **In the Console** (what the PCE was told): **Settings → Troubleshoot → Events** (click **Run** once), a firewall tampering event for lnx-01.
- **On the workload** (the VEN's own log), in the **lnx-01** tab:

```run
grep -i tamper /opt/illumio_ven_data/log/platform.log | tail
```

Compare the times: they should match. If a VEN can't reach the PCE, the log is the only evidence you'll have.

---

📘 L1 - Part 4: Evidence collection **(OPTIONAL)**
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

Every case gets a **case type**. The type tells you which evidence to collect before anyone works on it:

| Case type | Typical report | Evidence to collect |
|---|---|---|
| **UI** (the Console) | A page shows an error or wrong data, a setting won't save | Screenshot or screen recording, **HAR file**, **browser and version**, date and time, the Console page's address |
| **VEN** (install, pairing, activation, connectivity) | Pairing fails, a workload goes Offline, the VEN won't start | OS and version, VEN version, exact error text, install log / `agentmgr.log` / `platform.log` lines, `status` and `connectivity-test -v` output, **VEN support report**, timestamps |
| **Policy** | Traffic is blocked, or gets through, when it shouldn't | The policy and rule (screenshot), source, destination and port, the workload's **enforcement mode** and **Policy Sync** state, **Draft and Reported** decisions in Traffic, the **Policy Check** result |
| **Other** | Licensing, user access, documentation questions | A clear description, screenshots, what has already been tried |

A real case can change type as you learn more: "the Console says Offline" starts as UI and turns out to be VEN. The same table is in L2 Part 5.

What type is INC-1001? Within **VEN**: is it installation, pairing or activation? Is it a break/fix issue or a configuration problem on the customer's side?

---

**5) Support**

- Check the error against Illumio's public **VEN OS Support and Package Dependencies** page: https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html (use the default version it opens on)
- Take two **screenshots** for the case: the pairing script's FAILED output, and the pairing script itself (on the `Support-Web` page).
- **Rule out the pairing profile.** Open **Servers & Endpoints → Pairing Profiles → Support-Web** and check what the script was made from:
  - **Labels**: Role `Web`, Application `support`, Environment `Production`, Location `lab`. A wrong label here pairs the workload with the wrong labels, so the wrong rules apply.
  - **Enforcement**: Visibility Only. A profile set to Selective or Full can block traffic the moment a workload pairs.
  - **Key**: Uses Per Key and Key Lifespan. A key that has expired or been used up fails at **activation**, after the install has worked.
  - Here the profile is fine and the install itself failed, so the profile isn't the cause.
- Find what is stopping dnf. dnf's settings are in `/etc/dnf/dnf.conf`:

```run
cat /etc/dnf/dnf.conf
```

- Remove the `exclude=` line for `libnfnetlink`, then install the package. In the **lnx-02** tab:

```run
sed -i '/^exclude=libnfnetlink/d' /etc/dnf/dnf.conf
dnf install -y libnfnetlink
```

- Re-run the pairing script, then confirm the VEN is **Online**.
- Generate a support report on lnx-02, as in L1 Part 3, and check it was created. In the **lnx-02** tab:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

After a minute or so:

```run
ls -l /opt/illumio_ven_data/reports/
```

- **If the Console were involved** (say the pairing profile page showed an error), you'd also capture a **HAR file** of the Console page: a recording of the page's requests, made with the browser's **Developer Tools**. You'll make one, step by step, in L2 Part 4.
- In **Support Pages**, open **INC-1001**, add your notes and set its status to **Resolved**.

---

**6) Escalate?**

Would this case need Illumio Support? What would the escalation package have contained if the fix hadn't worked?

**Finish:** in **Support Pages**, open **INC-1001** and click **Check my fix**. It checks that lnx-02 has the library, the VEN is online, a support report exists, and the ticket has notes and is **Resolved**. A green **✅ PASS - ticket closed** bar means you're done.

---

📘 L1 - Part 5: Break it yourself **(OPTIONAL)**
==========

Make two common faults yourself, see exactly what each one looks like, then fix it. When a customer reports one of these, you'll recognise it.

| # | Test | Host | What you break | The sign to remember |
|---|---|---|---|---|
| 1 | **DNS failure** | win-02 | The PCE name points at the wrong address | **Wrong** address, connection times out |
| 2 | **Stopped VEN** | win-02 | The VEN services are stopped | `agent.goodbye` event, Online for ~15 min |

**Before you start**

- **Pair win-02:** copy the **Windows** pairing script from `Support-DB`, run it in the **win-02** tab, and check win-02 shows **Online** in **Workloads**. It pairs in **Idle** (L1 Part 1, step 2): set it to **Visibility Only**, as you did for win-01.
- **Your PCE** is `partner100.illum.io`. The tests below already use it.

> [!NOTE]
> In the Windows tabs, **Ctrl+C** doesn't clear the line: it adds stray characters (`╚`) to your command. Use **Esc** or **Backspace** instead.

---

### Test 1: DNS failure (win-02)

*Customer: "The server can't reach the Illumio Console."* Here the cause is DNS: the PCE name resolves to the wrong address. Work in the **win-02** tab.

**1) Set the PCE name:**

```run
$P = "partner100.illum.io"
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

You'll see `DIRECT connection failed`, `Timeout was reached` and `Failed to PUT .../heartbeat (internal error 28)`. Error 28 means the connection **timed out**. **No errors yet?** They can take up to about 5 minutes to appear: wait a minute and run it again. Only look at lines from after you broke DNS: older, unrelated errors (such as an HTTP 400) may be there too.

**5) Watch the Console.** Within about 5 minutes, win-02 shows **Offline** in **Workloads**. That's only because this lab sets the offline timer to 5 minutes; with the default (1 hour), it would stay **Online** for up to an hour.

**6) Fix it and prove it.** Remove the line, then test again. You should see a real address and **True**. The PCE has two real addresses, so it may not be the one you saw in step 2:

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
> **Remember:** the logs only say *timed out*, never *DNS*. What proves DNS is the **wrong address** in `Test-NetConnection`: **wrong address = DNS; right address but no connection = network or firewall.** And *"fixed, but the Console still says Offline"* is a common follow-up ticket: check that the VEN can reach the PCE, restart it, and give it a minute.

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

**3) Review the events.** Open **Settings → Troubleshoot → Events**, click **Run** once to load the list, and find the latest **`agent.goodbye`** event (*Workload shutdown*) with **win-02** under **Generated By**. A stopped VEN tells the PCE it's going. Note its **Timestamp**: that's when the 15 minutes below start.

**4) Check Workloads.** win-02 still shows **Online**, even though its VEN is stopped.

> [!IMPORTANT]
> **⏱️ win-02 stays Online for about 15 MINUTES. You don't need to wait: go straight to step 5.**
>
> **Why 15 minutes?** The VEN might just be rebooting, so the PCE waits for the **Decommission and IP Cleanup Timer** (15 minutes by default) before it shows **Offline**.
>
> **Want to see it go Offline?** Leave the VEN stopped, take a break or look back over your notes, and check **Workloads** again 15-20 minutes after the goodbye. Then do step 5.

**5) Fix it.** Start the VEN. If you didn't wait, win-02 simply stays **Online**; if you did, it shows **Online** again within about a minute:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' start
```

> [!IMPORTANT]
> **Remember:** two different timers decide when the Console shows **Offline**:
>
> | How the VEN goes quiet | Timer | In this lab |
> |---|---|---|
> | It can't reach the PCE (Test 1): heartbeats just stop | Disconnect and Quarantine | about 5 min (lab setting; the default is 1 hour) |
> | It's stopped or shut down (Test 2): it sends `agent.goodbye` | Decommission and IP Cleanup | about 15 min (default) |
>
> Events generated by **System**, such as *VEN missed a few heartbeats*, can list many VENs at once. Open the event and look for your hostname.

---

**Summary: telling the two apart**

| Test | Address from DNS | Connection to 443 | VEN services | Key evidence |
|---|---|---|---|---|
| 1 DNS failure | **Wrong** | Times out | Running | `Test-NetConnection` address |
| 2 Stopped VEN | Right | Works | **Stopped** | `agent.goodbye` in Events |

---

📗 L2 - Part 1: PLAN Sprint, Full enforcement and labels
==========

> [!IMPORTANT]
> **Day 2 is a fresh lab. Everything you built on Day 1 is gone**: the pairing profiles, the paired workloads and the policy. Step 1 builds them again, and everything you need is below, so you don't have to go back to Day 1.

**1) Rebuild the baseline**

**a) Create two pairing profiles.** Go to **Servers & Endpoints → Pairing Profiles → Add**, once for each:

| Setting | Profile 1 (Linux) | Profile 2 (Windows) |
|---|---|---|
| Name | `Support-Web` | `Support-DB` |
| Enforcement | **Visibility Only** | **Idle** |
| Node Type | Server VEN | Server VEN |
| Initial VEN Version | Current Default | Current Default |
| Label: Role | `Web` | `db` |
| Label: Application | `support` | `support` |
| Label: Environment | `Production` | `Production` |
| Label: Location | `lab` | `lab` |
| Uses Per Key | Unlimited Uses | Unlimited Uses |
| Key Lifespan | 6 Hours | 6 Hours |

If a label doesn't exist yet, create it (**Label Management → Labels → Add**). Then **Save → Generate Key**.

**b) Pair all four workloads.** Copy each profile's pairing script and run it in these tabs:

| Pairing script | Run it in |
|---|---|
| `Support-Web`, **Linux** script | **lnx-01** and **lnx-02** |
| `Support-DB`, **Windows** script | **win-01** and **win-02** |

**c) Set win-01 and win-02 to Visibility Only.** They pair in **Idle**. For each one: **Servers & Endpoints → Workloads**, open it, **Edit**, Enforcement **Visibility Only**, **Save**.

All four workloads now show **Online**, in **Visibility Only**.

**d) Create the Deny policy.** **Segmentation → All Policies → Add → Add from Scratch**:

- Name: `Support-Lab-Policy`
- Scope: Application `support`, Environment `Production`, Location `lab`

Click **Add Rule**. It opens with **Override Deny Rule** selected: change it to **Deny Rule**, then choose **Intra-Scope Rule**:

- Source: IP list **Any (0.0.0.0/0 and ::/0)**
- Destination: Role `db`
- Service: `rdp` (TCP 3389), not `S-RDP`

**Save**, then **Provision → Confirm & Provision**.

**e) Set lnx-01 and win-01 to Selective**, the same way as in step c. **Leave lnx-02 and win-02 in Visibility Only.**

> [!NOTE]
> lnx-02 and win-02 are the break/fix workloads for today's tickets. Keeping them in Visibility Only means policy can't block anything on them, so the fault each ticket adds is the only thing wrong.

**f) Test the Deny Rule.** Wait until win-01's **Policy Sync** shows **Active**, then run this in the **lnx-02** tab. It should say **BLOCKED**; if it says OPEN, wait a minute and try again:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

**g) Check your work** (CloudCLI). It should say **PASS**; if not, it lists what to fix:

```run
check-baseline l2
```

---

**2) Full enforcement**

In **Full**, a workload only allows traffic that an Allow Rule permits. Open **Segmentation → All Policies → Support-Lab-Policy** and add two **Allow Rules**:

| Source | Destination | Service | What it's for |
|---|---|---|---|
| Role `Web` | Role `db` | TCP 22 | The app's database check |
| Role `Web` | Role `Web` | TCP 8080 | lnx-02 browsing lnx-01's web page |

In **Destination Services**, choose **Port/Port Range** on the right of the menu, then type the port, for example `22 TCP`.

> [!NOTE]
> **Management access.** In Full, anything without an Allow Rule is blocked, and that includes the tools you use to manage the workload. In this lab, a ruleset named **`Instruqt Lab Access - do not change`** is already in place: it allows Instruqt's `sandbox-agent` (TCP 15778-15779), which serves your terminal tabs, into every workload.
>
> That ruleset covers only the tab's **incoming** connections. The agent also keeps an **outgoing** connection to Instruqt (TCP 443), which Full blocks if it ever has to reconnect. **If a tab stops responding while its workload is in Full** (for example after the lab is left idle), set that workload to **Selective** in the Console. The tab comes back within about a minute; then set it back to Full.
>
> On a customer's system there is no such rule: they must allow their own management path (SSH, RDP, monitoring agents) **before** moving a workload to Full. To find what a workload needs, run `ss -tlnp` and `ss -tnp state established` (Linux) or `netstat -ano` (Windows) on it, and check **Explore → Traffic** for its flows.

**Save**, then **Provision**.

> [!IMPORTANT]
> **Check that both Allow Rules are provisioned before you go to Full.** A rule that is only saved does nothing, and in Full the app would be blocked. **Segmentation → Drafts & Versions** should show nothing left to provision.

Now set **lnx-01** to **Full** (scroll down in the **Enforcement** menu to see it). Wait for its **Policy Sync** to show **Active**, then check in the **lnx-01** tab that the app still works:

```run
tail -5 /var/log/app-check.log
```

The newest line should say **OK**. If it says **FAIL - database unreachable**, check that the `Web` → `db` TCP 22 rule is there and **provisioned**, wait a minute, and run it again. Don't start the ticket in step 3 until it says OK.

Then run on **lnx-01**:

```run
/opt/illumio_ven/illumio-ven-ctl status
```

The last line, **Agent state**, shows the enforcement mode.

> [!NOTE]
> The VEN uses its own names for two of the modes: **Visibility Only** appears as **`illuminated`**, and **Full** as **`enforced`**.

```run
/opt/illumio_ven/illumio-ven-ctl --help
/opt/illumio_ven/illumio-ven-ctl check-env
```

In the `check-env` output, note the **PCE fully qualified domain name**, the **PCE port** (443) and the **Trusted root CA bundle file**. The VEN needs all three to reach the PCE. You'll check the name, the port and the certificate, in that order, in the tickets in Parts 2 and 3.

---

**3) Ticket INC-2001 (lnx-01): the app has stopped working**

*Customer: "Our web server lnx-01 suddenly can't reach its database. Nobody changed the policy, and nothing was provisioned."*

Start the ticket in the **CloudCLI** tab:

```run
scenario start T1
```

**What you know:** lnx-01 is in **Full**. It was working a minute ago. Nobody provisioned a policy change.

**Your task:** find what changed, put it right, prove the app works again, then finish the ticket.

**Clues** (use as few as you can):
1. In Full, traffic is only allowed if an Allow Rule covers it. What decides which rules cover a workload?
2. Rules select workloads by their **labels**. Compare lnx-01's labels with the **scope** of `Support-Lab-Policy`.
3. Don't trust the Map's **groups**: they can take **15 minutes or more** to redraw after a label change. Click **lnx-01** on the Map and check **Summary → Label Assignment**, or open it under **Servers & Endpoints → Workloads**: both show its **current** labels.

**Useful:**
- `tail -5 /var/log/app-check.log` (in the **lnx-01** tab): the app's own check, every 30 seconds
- **Explore → Traffic** (optional): new traffic takes about 15 minutes to show, so **don't wait for it**
- **Servers & Endpoints → Workloads → lnx-01**: its labels, enforcement and Last Applied Policy

**Finish:** in **Support Pages**, open **INC-2001**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

**a) Impact.** On **lnx-01**, see when the database check started to fail:

```run
tail -5 /var/log/app-check.log
```

lnx-02 → lnx-01 on TCP 8080 (the web page) is blocked too. Two things broke, and nobody touched the policy. **Explore → Traffic** shows both, but new traffic takes **about 15 minutes** to appear, so don't wait for it.

**b) What changed.** Open **Servers & Endpoints → Workloads → lnx-01**. Its labels are now Role **db** and Environment **Development**. (On the Map, lnx-01 may still sit in its old Web / Production group for 15 minutes or more, but click it and its **Summary → Label Assignment** already shows **db** and **Development**.) `Support-Lab-Policy` is scoped to support / **Production** / lab, so none of its rules cover lnx-01 any more, and in Full everything without a rule is blocked. Its **Last Applied Policy** time matches the first FAIL in the log.

**c) Fix.** On lnx-01's page click **Edit**, and set its labels back to exactly these (the same as its `Support-Web` pairing profile):

| Label | Value |
|---|---|
| Role | **Web** |
| Application | **support** |
| Environment | **Production** |
| Location | **lab** |

Pick the existing labels from the list: don't create new ones. **Save**. A label change is applied straight away: there is nothing to provision.

**d) Prove it.** Wait about **2 minutes**, then check the log in the **lnx-01** tab. Wait until it shows **OK** again before you click **Check my fix**, which only checks the labels and your notes:

```run
tail -3 /var/log/app-check.log
```

> [!IMPORTANT]
> **Remember:** labels are part of the policy. Changing a workload's labels can remove every rule that applied to it, without anyone touching the policy. Your **lnx-01** tab kept working only because of the lab's `Instruqt Lab Access` ruleset: on a real system, the customer would have lost their management access too.

**e) Close the ticket.** Open the **Support Pages** tab and click **INC-2001**:

1. **Case notes:** write what changed (lnx-01's labels), how you found it, and how you fixed it. A sentence or two is enough.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done.

</details>

---


📗 L2 - Part 2: VEN-to-PCE communication **(OPTIONAL)**
==========

To talk to the PCE, a VEN needs three things, **in this order**:

| Step | What the VEN needs | How you check it |
|---|---|---|
| 1 | **Name:** the PCE name resolves to the PCE's real address | Linux `getent hosts` / Windows `Resolve-DnsName` |
| 2 | **Port:** it can connect to that address on **TCP 443** | Linux `nc -zv` / Windows `Test-NetConnection` |
| 3 | **Certificate:** it trusts the PCE's certificate | `openssl s_client` (Part 3) |

INC-2002 below breaks one of these. Check the steps in order: the first one that fails is your cause.

**Before you start**

- lnx-02 and win-02 must be paired and **Online** (Part 1, step 1).
- **Your PCE** is `partner100.illum.io`. The commands below already use it.

- **Start both tickets now.** They break different workloads (lnx-02 and win-02), so they don't interfere. Work **INC-2002 first**; by the time you finish it, win-02's outage will be over and INC-2003 is an investigation of what happened:

Run this in the **CloudCLI** tab:

```run
scenario start T2
scenario start T3
```

---

### Ticket INC-2002 (lnx-02)

*Customer: "lnx-02 stopped talking to the Illumio Console after last night's change window."*

*(Already started above with `scenario start T2`.)*

**What you know:** lnx-02 was Online before the change window. Within about 5 minutes the Console shows it **Offline**.

**Your task:** check the three steps in order, find which one is broken and why, fix it, then finish the ticket.

**Clues** (use as few as you can):
1. Step 1: does the name give the PCE's real addresses?
2. Step 2: if the name is fine but the port test fails, something on lnx-02's **path** stops the traffic.
3. A "change window" often means someone changed the network: look at lnx-02's **routes**.

**Useful** (in the **lnx-02** tab):
- `getent hosts partner100.illum.io`: step 1, the address lnx-02 uses for the PCE
- `nc -zv -w 5 partner100.illum.io 443`: step 2, does TCP 443 connect?
- `ip route`: lnx-02's routing table
- `/opt/illumio_ven/illumio-ven-ctl connectivity-test -v`: the VEN's own test of its connection to the PCE (`-v` shows the result; without it, a pass prints nothing)

**Finish:** in **Support Pages**, open **INC-2002**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-02** tab.

**a) Step 1, the name.** The PCE's real addresses (Cloudflare): the name is fine.

```run
getent hosts partner100.illum.io
```

**b) Step 2, the port.** It fails at once (`Invalid argument`): something on lnx-02 stops the traffic before it leaves. The VEN's own test agrees: **Failed connectivity test with PCE**.

```run
nc -zv -w 5 partner100.illum.io 443
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

`connectivity-test` tells you *that* the VEN can't reach the PCE; `getent` and `nc` tell you *which step* fails.

**c) Find it.** List the routes. The PCE's addresses each have a **blackhole** route: lnx-02 throws away anything sent to them. Someone added these in the change window.

```run
ip route
```

On a real ticket, don't just delete them: tell the customer which routes break the VEN and ask who added them. That's the **Assign** step of CASE.

**d) Fix it.** Remove the blackhole routes, then test the port again. It should say **Connected**:

```run
ip route flush type blackhole
nc -zv -w 5 partner100.illum.io 443
```

**e) Bring the VEN back now** (or wait for its next try), and run the VEN's test again, with `-v`:

```run
/opt/illumio_ven/illumio-ven-ctl restart
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

It shows `partner100.illum.io 204 pass` and a **Last Successful HB** (heartbeat) time. Without `-v` a pass prints **nothing at all**, which proves nothing in a case note: use `-v` for evidence.

**f) Check the Console.** **Servers & Endpoints → Workloads → lnx-02** (refresh): **Online** within about a minute.

> [!IMPORTANT]
> **Remember:** right address but the port fails = the **path**, not DNS. On the workload, check its **routes**; then ask about firewalls and proxies between it and the PCE.

**g) Close the ticket.** Open the **Support Pages** tab and click **INC-2002**:

1. **Case notes:** write which step failed, the routes you found, and how you fixed it. A sentence or two is enough.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done.

</details>

---

### Ticket INC-2003 (win-02)

*Customer: "win-02 dropped off the Illumio Console this morning and came back by itself. We can't see why. Did the VEN fail?"*

*(Already started above with `scenario start T3`.)*

**What you know:** the outage may still be going on, or already over, when you get here: win-02 can show **Offline** or **Online**. It doesn't matter. The **Events** list keeps the history, so you'll rebuild the timeline from there. Work in the **Console** only: during the outage nobody can log in to win-02 (its tab stops responding too), which is how many real tickets start.

**Your task:** fill in this timeline from **Settings → Troubleshoot → Events** (and **Workloads**), decide whether the VEN failed, and say what the customer should check.

| | Time | Event / evidence |
|---|---|---|
| 1 | | The PCE marked win-02 **offline** |
| 2 | | Did win-02 say **goodbye** just before that? |
| 3 | | win-02 back **online** (or still offline now) |
| 4 | | **Conclusion:** did the VEN fail? What should the customer check? |

**Clues** (use as few as you can):
1. On the Events page, click **Run** once to load the list. Events are listed newest first. System events don't show the workload in the list: **open** an event to see which workload it's about and what changed.
2. A VEN that is stopped or restarted says goodbye first: an **`agent.goodbye`** event from the workload (L1 Part 5, Test 2). Compare **timestamps**: is there one just **before** win-02 went offline?
3. No goodbye means the VEN simply stopped checking in: the network or the whole server went away.

**Finish:** in **Support Pages**, open **INC-2003** and write your timeline, your conclusion and what you'd ask the customer to check. Set it to **Resolved** and click **Check my fix**. It passes once win-02 is back **Online** (up to about 15 minutes after the ticket started); if it's still offline, carry on with Part 3 and come back.

<details>
<summary><b>🔓 Walkthrough: step-by-step investigation</b> (open if you're stuck, or to check your work)</summary>

**a) Find when win-02 went offline (timeline row 1).** In the Console:

1. Open **Settings → Troubleshoot → Events**.
2. Click the **Run** button once. The list stays empty until you do.
3. The newest events are at the top. In the **Event** column, find **`system_task.agent_offline_check`**. Its description is *VEN marked offline* and **Generated By** is **System**. Its **Timestamp** must be **after** you started the ticket.
4. You'll probably see **two** of these: one for **lnx-02** (INC-2002) and one for **win-02**. Click each event's name to open it, and look under **Resource Change** for `workload.hostname = 'win-02'` and **`Online: No`**. That's the one you want.
5. **Make a note of the Timestamp** so you can add it to the support ticket (**INC-2003**) later. This is row 1 of your timeline.

> [!NOTE]
> The PCE marks a VEN offline when it hasn't heard from it for the **Disconnect and Quarantine** time (5 minutes in this lab), counted from its **last heartbeat**. So the real outage started up to 5 minutes **before** row 1.

**b) Did win-02 say goodbye? (timeline row 2)**

1. In the same list, look for **`agent.goodbye`** with **win-02** under **Generated By**, just before your row 1 time.
2. There isn't one. (A goodbye from **lnx-02** is your own VEN restart in INC-2002: ignore it.)
3. **Make a note for the ticket:** "No goodbye from win-02".

**No goodbye means the VEN wasn't stopped. It lost contact.**

**c) When did win-02 come back? (timeline row 3)**

1. Look for **`workload.online`** with **win-02** under **Generated By**, after your row 1 time.
2. **Make a note of the Timestamp** for the ticket.
3. Not there yet? win-02 is still offline. Wait a few minutes, then click **Refresh** (top right).

**Nobody touched win-02: the VEN reconnected by itself.**

**d) Your conclusion (timeline row 4)**

| Question | Answer |
|---|---|
| Did the VEN fail? | **No.** It lost contact, then reconnected by itself |
| What was the cause? | A **network or server outage** on the customer's side |
| What should the customer check? | win-02's **network connection**, and its **Windows System event log** for that time |

> [!IMPORTANT]
> **Remember:** **goodbye** = the VEN was stopped (or the server shut down cleanly). **No goodbye** = it went silent: the network or the host. The Events history tells you which, even after the workload is back and even when you can't log in to the server.

**e) Close the ticket.** Open the **Support Pages** tab and click **INC-2003**:

1. **Case notes:** write the two times, "No goodbye from win-02", and your conclusion from step d.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done. If it says win-02 isn't back online yet, wait and try again: it can take up to about 15 minutes from the start of the ticket.

</details>

---


📗 L2 - Part 3: Logs and support reports
==========

This part is a short warm-up, then two tickets:

| | What you do | Is anything broken? |
|---|---|---|
| **Warm-up** | Look at the logs and a support report on a healthy server | **No.** There is no ticket to start yet |
| **Ticket 1** | **INC-2004** | Yes: you start it with `scenario start T4` |
| **Ticket 2** | **INC-2005** | Yes: you start it with `scenario start T5` |

---

### Warm-up: logs and support reports (nothing is broken yet)

> [!IMPORTANT]
> **Don't look for a fault here.** lnx-02 is healthy. You're learning what normal looks like, so you can spot what's wrong in the two tickets that follow.

Work in the **lnx-02** tab. The VEN logs are in `/opt/illumio_ven_data/log/` (`platform.log`, `agentmgr.log`). On Windows they're in `C:\ProgramData\Illumio\log`.

**a) Search the logs for errors and warnings.** The newest lines are at the bottom:

```run
grep -E "ERROR|WARN" /opt/illumio_ven_data/log/platform.log | tail -10
grep -E "ERROR|WARN" /opt/illumio_ven_data/log/agentmgr.log | tail -10
```

**Not every ERROR is your problem.** A healthy VEN logs some too: on lnx-02, `'get_current_files_hash_impl' failed to open ... ipt.rules.v6` every ten minutes or so, a `FIPS is not enabled` warning, and `[file_based_cache] Can't get mod time` just after pairing. Look for errors that **start when the problem started**, and that **stop when you fix it**. An error that was there all along is background noise.

If you did Part 2, you'll also see INC-2002's connection errors in `agentmgr.log`. They stopped when you fixed it.

**b) Generate a support report.** It's the VEN's own evidence package:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

It runs in the background and, after a minute or so, writes `/opt/illumio_ven_data/reports/illumio-agent-report.tgz` (each new report replaces the last).

**c) See what's inside**, without unpacking it. If it says *No such file*, the report isn't finished: wait a minute and run it again.

```run
tar -tzf /opt/illumio_ven_data/reports/illumio-agent-report.tgz | cut -d/ -f2 | sort -u
```

Everything sits in one folder named **`agent-<org ID>-<agent ID>-<date and time>`**, for example `agent-5704217-24488322974188463-20261214164429`. The name alone tells Support **which org, which VEN, and when**. Inside:

| Folder | What's in it | Why it matters |
|---|---|---|
| **`log`** | The VEN logs: `platform.log`, `agentmgr.log` and the rest | The same lines you grep for by hand, with the history before you arrived |
| **`firewall`** | The rules the VEN actually **programmed** on the host | Compare with what the PCE **intended** (Policy Check, Traffic): if they differ, the problem is enforcement, not policy |
| **`config`** | The VEN's own settings | Which PCE it talks to, and how it's set up |
| **`system`** | The host's state at that moment: `route`, `resolv.conf`, `os-release`, `hostname`, `netstat`, `ip`, `sysctl`, `systemctl`, SELinux status… | `route` would show INC-2002's blackhole routes; `resolv.conf` shows the DNS servers; `os-release` the OS for the case |
| `agentmon`, `backup`, `containers`, `dumps`, `ipsec` | Health monitor data, earlier config, container, crash dump and IPsec details | Mostly for Illumio Support |

**d) Read a single file**, for example the routing table at the time of the report:

```run
tar -xzOf /opt/illumio_ven_data/reports/illumio-agent-report.tgz --wildcards '*/system/route'
```

It prints the same as `ip route` did when the report was made: on a healthy lnx-02, just the `default via ...` line and its gateway. A `blackhole` line here would be proof of INC-2002's cause, captured at that moment.

**e) Find the report in the Console**

The VEN also **uploads** every report to the PCE. Within a minute or so it appears under **Settings → Troubleshoot → VEN Support Bundles**, with the VEN's name, **Generated At** and a **Download** button. A report made on the command line shows **Generated By: Unknown**. This matters for support:

- You, or Illumio Support, can fetch the report **from the Console**, without logging in to the customer's server.
- Reports **survive the workload**. If a VEN is unpaired, its old reports stay listed as **`<name> (Unpaired)`** and can still be downloaded, even though the unpair deleted them from the server. That older report shows how the workload looked **before** things went wrong (you'll use this in INC-2007).
- Before asking a customer for logs, **look here first**: the evidence you need may already be uploaded.

> [!NOTE]
> **Does a new report replace the old one?**
>
> | Where | What's kept |
> |---|---|
> | **On the server** | Only the **latest**. Each new report overwrites `illumio-agent-report.tgz` |
> | **On the PCE** | **Earlier reports too**. Each one has its own row in **VEN Support Bundles** |
>
> So make a report **before** you fix anything, then another after: you can download both from the Console. **If the VEN can't reach the PCE, the report can't upload**, and the copy on the server is the only one. Copy it before you make another:
>
> `cp /opt/illumio_ven_data/reports/illumio-agent-report.tgz /root/report-before-fix.tgz`

> [!IMPORTANT]
> **Always attach a support report** to an escalation. It holds the logs **and** the host's state (routes, DNS, OS, firewall rules) in one file, at one moment, so Support can check every layer even after the customer has changed the server.

---

### Ticket 1: INC-2004 (lnx-02)

*Customer: "lnx-02 was restored from an old snapshot this morning and now the VEN can't connect."*

Start the ticket in the **CloudCLI** tab:

```run
scenario start T4
```

**What you know:** the VEN is installed and was working. Since the restore, it can't connect, and the Console shows lnx-02 **Offline** within about 5 minutes.

> [!IMPORTANT]
> **⏱️ You don't need to wait for Offline: start on the workload now.** The PCE takes about 5 minutes to notice. If you fix it sooner, lnx-02 may never show **Offline**, and that's fine.

> [!IMPORTANT]
> **Work this ticket from CloudCLI over SSH**, not in the lnx-02 tab: whatever broke the VEN can also stop the lnx-02 tab reconnecting. In **CloudCLI** run `ssh lnx-02` (answer `yes` if asked); the prompt changes to `root@lnx-02`. Type `exit` to leave when you're done.

**Your task:** find the cause in the logs, fix it, prove the VEN reconnects, then finish the ticket.

**The three steps.** To talk to the PCE, a VEN needs three things, **in this order**. Check them in order: the first one that fails is your cause. (Same table as Part 2.)

| Step | What the VEN needs | How you check it |
|---|---|---|
| 1 | **Name:** the PCE name resolves to the PCE's real address | Linux `getent hosts` / Windows `Resolve-DnsName` |
| 2 | **Port:** it can connect to that address on **TCP 443** | Linux `nc -zv` / Windows `Test-NetConnection` |
| 3 | **Certificate:** it trusts the PCE's certificate | `openssl s_client` |

**Clues** (use as few as you can):
1. Work the three steps above: name, port, certificate. Which is the first to fail?
2. If the name and port are fine, test the certificate. Then read `platform.log`: what does it say about the certificate, and what **dates** are on the log lines?
3. A certificate can be valid and still look "expired" to a workload. What does a restored snapshot often get wrong?

**Useful** (on lnx-02, over `ssh lnx-02`):
- `getent hosts partner100.illum.io`: step 1, the name
- `nc -zv -w 5 partner100.illum.io 443`: step 2, the port
- `openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify`: step 3, the certificate
- `grep -iE "certif|ssl|tls|expired" /opt/illumio_ven_data/log/platform.log | tail -5`: certificate errors in the VEN log
- `date` and `timedatectl`: the clock, and whether time sync is on

**Finish:** in **Support Pages**, open **INC-2004**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in **CloudCLI**, logged in to lnx-02:

```run
ssh lnx-02
```

**a) Steps 1 and 2 are fine.** The name gives a real PCE address, and the port connects:

```run
getent hosts partner100.illum.io
nc -zv -w 5 partner100.illum.io 443
```

**b) Step 3, the certificate:**

```run
openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify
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

The date is about **3 years ahead**, `System clock synchronized: no`, and `NTP service: inactive`. Time sync was switched off, so the wrong clock was never corrected. To this workload, the PCE's certificate looks expired, and so does every other certificate: that's also why the lnx-02 tab can't reconnect.

**e) Fix it.** Turn time sync back on, step the clock, and check the date is today. If it isn't yet, wait 10 seconds and run `chronyc makestep` again:

```run
systemctl enable --now chronyd
timedatectl set-ntp true
chronyc makestep
date
```

**f) Prove it.** The certificate check now passes (`Verify return code: 0 (ok)`). Restart the VEN so it reconnects:

```run
openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify
/opt/illumio_ven/illumio-ven-ctl restart
```

**g) Check the Console.** Open **Servers & Endpoints → Workloads → lnx-02** (refresh the page). Within about a minute of the restart, **Connectivity** shows **Online** and **Last Heartbeat Received** is just now. That's the customer's problem solved, so it's the last thing to confirm before you finish the ticket.

**h) Evidence.** Generate a support report for the ticket:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
exit
```

The lnx-02 tab works again too, now the clock is right.

> [!IMPORTANT]
> **Remember:** "certificate has expired" when the certificate is fine means **check the clock first**. Restored snapshots, paused VMs and broken NTP are the usual causes. Log timestamps in the future are the giveaway.

**i) Close the ticket.** Open the **Support Pages** tab and click **INC-2004**:

1. **Case notes:** write the certificate error, the wrong date, and how you fixed it. A sentence or two is enough.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done.

</details>

---

### Ticket 2: INC-2005 (lnx-02)

*Customer: "Policy changes aren't reaching lnx-02 any more, and the Console says it's offline."*

Start the ticket in the **CloudCLI** tab:

```run
scenario start T5
```

**What you know:** this one is slower to show in the Console. lnx-02 stays **Online** for about **15 minutes** before it shows **Offline**, because a VEN that is stopped tells the PCE it's going. You don't have to wait: start on the workload.

> [!NOTE]
> **In this lab you'll probably never see lnx-02 go Offline.** The customer's VEN stopped hours ago, so their Console shows **Offline**. Yours stopped a minute ago, and most learners fix it well inside the 15 minutes, so **Workloads** still shows **Online** the whole time. That's expected, not a sign the ticket didn't start. A stopped VEN is still **Online** in the Console for up to 15 minutes, so don't rule out a stopped VEN just because the Console says Online. If you want to see it change, wait 15 minutes before you fix it.

**Your task:** find the cause, fix it so it **stays** fixed after a reboot, prove the VEN is back, then finish the ticket.

**Clues** (use as few as you can):
1. Before checking the path to the PCE, check the VEN itself. Is it running?
2. In **Settings → Troubleshoot → Events**, look for an event from lnx-02 saying it was shutting down.
3. The VEN runs as a system service. Starting it fixes it **now**, but will it start again after the next reboot?

**Useful** (in the **lnx-02** tab):
- `/opt/illumio_ven/illumio-ven-ctl status`: are the VEN's services running?
- `systemctl is-enabled illumio-ven`: will the VEN start after a reboot?
- `tail -20 /opt/illumio_ven_data/log/agentmgr.log`: the VEN's most recent log lines
- **Settings → Troubleshoot → Events** in the Console

**Finish:** in **Support Pages**, open **INC-2005**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-02** tab.

**a) Is the VEN running?**

```run
/opt/illumio_ven/illumio-ven-ctl status
```

The services are **stopped**. That's why policy can't reach it: there's nothing running to receive it.

**b) The Console.** **Settings → Troubleshoot → Events** (click **Run** once) shows an **`agent.goodbye`** event from lnx-02 (*Workload shutdown*). A stopped VEN tells the PCE it's going, so the PCE waits about 15 minutes before showing it **Offline**. If **Workloads** still shows lnx-02 **Online**, that's why: the timer hasn't run out yet.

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

All services **running**, and **enabled**. Refresh **Workloads**: lnx-02 is **Online** (if it never went Offline, it just stays Online). In **Events** you'll find the **`agent.goodbye`** from lnx-02, but probably **no** "came back online" event: the PCE never marked lnx-02 offline, so as far as it's concerned nothing came back. Your evidence of the fix is on the workload instead:

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

`pass`, and a **Last Successful HB** after the time of the goodbye: the VEN is talking to the PCE again. For your notes: stopped at the goodbye's time, running again from that heartbeat.

> [!IMPORTANT]
> **Remember:** always check the VEN is running **before** testing the network. And check it's **enabled** at boot: a VEN that's running but disabled is a ticket waiting for the next reboot.

**f) Close the ticket.** Open the **Support Pages** tab and click **INC-2005**:

1. **Case notes:** write when the VEN stopped, that it was disabled at boot, and how you fixed it. A sentence or two is enough.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done.

</details>

---

📗 L2 - Part 4: Troubleshooting datacenter policy
==========

Is it policy, or is it the product?

**Before the ticket: how policy is built.** Open **Segmentation → All Policies** and discuss these with your instructor, using this lab's own policies:

1. **Rule types.** There are three: **Override Deny**, **Allow** and **Deny**. Which wins when two rules match the same connection?
2. **Policy types.** `Support-Lab-Policy` covers one application. `Instruqt Lab Access - do not change` covers every workload. Look at the **Organization Policies** and **Application Policies** tabs: which policy is which type?
3. **Scope.** Which workloads does `Support-Lab-Policy` apply to? What would happen to its rules if a workload's labels changed (as in L2 Part 1's INC-2001)?
4. **Intra-Scope vs Extra-Scope.** Open `Support-Lab-Policy` and find the **Scope Type** column. Your Deny Rule's source is an IP list (**Any**), not a workload. Which scope type does it have?

<details>
<summary><b>Suggested answers</b> (open after your discussion)</summary>

1. **Override Deny** first, then **Allow**, then **Deny**. Whatever matches no rule falls to the enforcement mode: allowed in Selective, blocked in Full. An Allow Rule beats a Deny Rule. Only an Override Deny blocks traffic that an Allow Rule permits. Policy Check (in the walkthrough below) counts matches in this order.
2. `Support-Lab-Policy` is an **application** policy: rules for one app, written for that app's needs. `Instruqt Lab Access` is an **organization** policy: one rule for every workload in the org, like "block risky ports everywhere" or "always allow the management tools".
3. The scope is the label set Application `support`, Environment `Production`, Location `lab`. Rules only apply to workloads that have **all** of those labels. Change a label, and the workload falls out of scope and loses those rules, with nothing on the workload itself showing why.
4. All three of your rules are **Intra-Scope**, including the Deny Rule from **Any**. The scope is about **workloads**, and an IP list isn't one, so it doesn't make a rule Extra-Scope. In an **Extra-Scope** rule, the policy's scope only applies to the **destination**, so the source can be workloads outside the scope, such as another app connecting to `db`.

</details>

### Ticket INC-2006 (win-01)

*Customer: "Our security team says RDP to the database server win-01 is blocked by policy, but connections are still getting through."*

**1. Before you start the ticket, check that RDP is blocked.** In the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It should say **BLOCKED**: the Deny Rule is working. If it says **OPEN**, set **win-01** to **Selective** in the Console, wait for its **Policy Sync** to show **Active**, then test again.

**2. Start the ticket** in the **CloudCLI** tab:

```run
scenario start T6
```

**What you know:** the Deny Rule for RDP to `db` is in `Support-Lab-Policy`, and it was working just before the ticket started: your test said **BLOCKED**.

**Your task:** prove whether RDP really gets through, find out why the rule isn't working, decide whether it's a configuration problem or a product issue for Illumio Support, fix it, then finish the ticket.

**Clues** (use as few as you can):
1. Reproduce it first: run the same RDP test from **lnx-02** again. What changed? If it still says **BLOCKED**, wait a minute and try again.
2. Is the rule still there and provisioned? If so, the rule isn't the problem. What decides whether a workload **enforces** its rules?
3. Use **Policy Check** to see what policy says about RDP from lnx-02 to win-01. Does it match your test?

**Useful:**
- `timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"` (in the **lnx-02** tab): tests RDP to win-01
- **Segmentation → All Policies → Support-Lab-Policy**: is the Deny Rule there and provisioned?
- **Servers & Endpoints → Workloads → win-01**: its enforcement mode
- **Settings → Troubleshoot → Policy Check**: which rule *should* apply to lnx-02 → win-01 on TCP 3389?
- **Explore → Traffic** (optional): the **Policy Decision** for RDP to win-01. New traffic takes about 15 minutes to show, so **don't wait for it**

**Finish:** in **Support Pages**, open **INC-2006**, add your notes and set its status to **Resolved**. Then click **Check my fix**.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

**a) Reproduce it.** In the **lnx-02** tab:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It said **BLOCKED** before the ticket, and now it says **OPEN**: the customer is right. If it still says BLOCKED, wait a minute and try again.

**b) The rule.** **Segmentation → All Policies → Support-Lab-Policy**: the Deny Rule (Any → db, TCP 3389) is still there, enabled and provisioned. The rule is fine.

**c) The workload.** **Servers & Endpoints → Workloads → win-01**: it's **Online** and its **Policy Sync** is **Active**, so win-01 is talking to the PCE. But its enforcement is now **Visibility Only**. In Visibility Only, the VEN reports traffic but enforces **no** rules, not even Deny Rules.

**d) Policy Check.** Ask the Console what policy *says* about this connection: **Settings → Troubleshoot → Policy Check**.

- **Source:** Workloads: `lnx-02`
- **Destination:** Workloads: `win-01`
- **Destination Port and Protocol:** `3389 TCP`
- Click **Check**.

The banner says **Result: Connection is blocked by deny rules**. Below it, **Match Rules** counts the three kinds of rule in the order the PCE applies them: **Override Deny Rules** 0, **Allow Rules** 0, **Deny Rules** 1. The Deny Rule listed is yours: `Support-Lab-Policy`, **Any (0.0.0.0/0 and ::/0)** → `db`, `3389 TCP`, scope `support` / `Production` / `lab`, **Enabled**.

So policy says **blocked**, but your test in step a said **OPEN**. When Policy Check and reality disagree, the rule is fine and the workload isn't **enforcing** it. Policy Check answers *"what should happen"*; Traffic and your own test answer *"what did happen"*: you need both.

**e) Traffic (OPTIONAL).**

> [!IMPORTANT]
> **Don't wait for this one.** New traffic takes **about 15 minutes** to show in the Console. You already have your evidence: RDP is **OPEN**, win-01 is in **Visibility Only**, and Policy Check says **blocked**. Have a quick look, then go on to step f.

1. Go to **Explore → Traffic**. Set Destination `win-01` and Service `3389 TCP`, then click **Run**.
2. Change **Reported View** (top right of the table) to **Draft View**, so you see both decision columns.
3. Check **Last Detected** (the last column of the row), not the **Timestamp** above the table, which is only when you clicked Run:

| Last Detected | What you see |
|---|---|
| **Before** you started the ticket | Old traffic, so it still says **Denied**. That's normal: go on to step f |
| **After** you started the ticket | **Unenforced Deny**: the Deny Rule matches this traffic, but win-01 isn't enforcing it |

**f) Decision.** The product is doing exactly what it was told: this is a **configuration** problem (someone changed win-01's mode), which the partner or customer fixes. No escalation to Illumio Support. Find out who changed it and why, so it doesn't happen again.

**g) Fix it.** Set **win-01** back to **Selective**. Wait for its **Policy Sync** to show **Active**, then test again from **lnx-02**:

```run
timeout 5 bash -c "</dev/tcp/win-01/3389" && echo "RDP port OPEN" || echo "RDP port BLOCKED"
```

It should say **BLOCKED** again. If it still says **OPEN**, win-01 is still applying the change: it can take a few minutes, so wait a minute and try again.

> [!IMPORTANT]
> **Remember:** "the rule is there but traffic gets through" usually means the **destination isn't enforcing**. Check its enforcement mode and Policy Sync before you suspect the product.

**h) Close the ticket.** Open the **Support Pages** tab and click **INC-2006**:

1. **Case notes:** write the mode win-01 was in, your evidence, and why it isn't a product issue. A sentence or two is enough.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done.

</details>

---

### Exercise: make a HAR file

INC-2006 turned out to be a policy setting. When the **Console itself** seems wrong (a page shows an error, or a setting won't save), Illumio Support asks for a **HAR file**: a recording of every request the Console page made and the answers it got. Make one now, so you know how:

**a) Open the tools.** In the Console, go to **Settings → Troubleshoot → Policy Check**. In **that same tab**, open **Developer Tools** (F12, or Cmd+Option+I on a Mac) and click **Network**. It only records the tab you open it in.

**b) Get ready to record.** Follow the line for your browser:

- **Chrome:** tick **Keep log** (called **Preserve log** in some versions), click **All**, then click **⊘** to clear the list.
- **Firefox:** click the **cog ⚙** at the right-hand end of the Network toolbar and tick **Persist Logs**. Click **All**, then click the **bin** to clear the list.

**c) Run a check.** Source `lnx-02`, Destination `win-01`, `3389 TCP`, **Check**. A lot of requests can appear, even hundreds. Most are the Console's own background traffic.

**d) Save the HAR file:**

- **Chrome:** click the **down arrow ⤓** in the Network toolbar, then **Save**.
- **Firefox:** click the **cog ⚙** → **Save All as HAR**.

**e) Find your check.** Type this in the **filter** box at the top of the Network tab:

```
policy_check
```

About six rows are left. Look at the real requests and ignore the others, which are only the browser asking permission first:

| | Chrome (**Type** column) | Firefox (**Method** column) |
|---|---|---|
| **Look at** | `fetch` | `GET` |
| **Ignore** | `preflight` | `OPTIONS` |

**What Support looks for:**

- **Status:** `200` means the PCE answered. A `4xx` or `5xx` is the call that failed.
- **Time:** shows whether the call was slow.
- **Response:** click a row, then **Response**, to see what the PCE answered.

On a real case, filter for the page or action that went wrong. Errors on other rows can be normal background noise.

> [!IMPORTANT]
> A HAR file can contain your **session cookies**: only share it with Illumio Support.

---


📗 L2 - Part 5: Build and escalate a complete case
==========

One last ticket. Work it **on your own**, from Capture to Escalate. It has **more than one cause**: fixing one shows you the next.

1. **Capture** the customer report, environment, scope, impact and timeline.
2. **Assign** the case type and pick the matching evidence from the **case type table** below.
3. **Support** it: commands, log lines and screenshots for **each** cause.
4. **Escalate**: write the problem summary and decide on the escalation path.

| Case type | Typical report | Evidence to collect |
|---|---|---|
| **UI** (the Console) | A page shows an error or wrong data, a setting won't save | Screenshot or screen recording, **HAR file**, **browser and version**, date and time, the Console page's address |
| **VEN** (install, pairing, activation, connectivity) | Pairing fails, a workload goes Offline, the VEN won't start | OS and version, VEN version, exact error text, install log / `agentmgr.log` / `platform.log` lines, `status` and `connectivity-test -v` output, **VEN support report**, timestamps |
| **Policy** | Traffic is blocked, or gets through, when it shouldn't | The policy and rule (screenshot), source, destination and port, the workload's **enforcement mode** and **Policy Sync** state, **Draft and Reported** decisions in Traffic, the **Policy Check** result |
| **Other** | Licensing, user access, documentation questions | A clear description, screenshots, what has already been tried |

### Ticket INC-2007 (lnx-02)

*Customer: "lnx-02 has vanished from the Illumio Console. Our admin ran the pairing script again and it fails. We need it back today."*

**Before you start:** lnx-02 must be **Online**, with every other lnx-02 ticket fixed.

Start the ticket in the **CloudCLI** tab:

```run
scenario start T7
```

**What you know:** the customer's admin has already tried the obvious fix (the pairing script) and it didn't work. Don't take their word for what happened: check each step yourself.

**Your task:** find **every** cause, fix them, get lnx-02 paired and **Online** again, generate a **support report** for the evidence package, and write a case another engineer could pick up.

**Clues** (use as few as you can):
1. Start in the Console. Is lnx-02 there at all? What do **Settings → Troubleshoot → Events** say lnx-02 did, and when?
2. Is there a VEN on lnx-02 at all? Then run the pairing script yourself and read **where** it fails. Each failure is one cause.
3. `dig` and `nslookup` are missing on lnx-02. Why might that be, and what else might be missing? `getent hosts` still works.

**Useful** (in the **lnx-02** tab):
- `rpm -q illumio-ven`: is the VEN installed?
- `getent hosts partner100.illum.io`: does the PCE name resolve?
- `nc -zv -w 5 partner100.illum.io 443`: can lnx-02 connect to it?
- `ip route`: is anything in the routing table stopping it?
- `dnf repolist --all | grep -i appstream`: is a package repository disabled? (without the `grep`, the list is long)
- The `Support-Web` pairing script (**Servers & Endpoints → Pairing Profiles → Support-Web → Generate Key**)

**Finish:** in **Support Pages**, open **INC-2007** and write the full case: each cause, the evidence for it, the fix, and your escalation decision. Set it to **Resolved** and click **Check my fix**. Then click **Copy all my cases**, paste them into a document on your own computer, and review them with your instructor.

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-02** tab.

**a) The Console.** **Servers & Endpoints → Workloads**: lnx-02 is **gone**. The workload record is deleted, so **Events** is the only history left. In **Settings → Troubleshoot → Events**, click **Run** once, then find **`agent.deactivate`** *"VEN unpaired"*, **Generated By lnx-02**: the VEN was unpaired. Note the time: it's the start of your timeline.

> **Was it done in the Console or on the server?** A Console unpair also leaves an **`agents.unpair`** event just before this one, **Generated By** the user who did it. There isn't one here, so the VEN was unpaired on lnx-02 itself.

**b) Cause 1: the VEN has been removed.**

```run
rpm -q illumio-ven
```

`package illumio-ven is not installed`. Unpairing removes the VEN, so it has to be paired again.

**c) Cause 2: the path.** Copy the **Linux** pairing script from `Support-Web` (**Generate Key** if needed) and run it. It fails at the very first step, downloading the installer from the PCE: **`curl: (7) Couldn't connect to server`**. Nothing was installed. Check the name, then the port, then the routes:

```run
getent hosts partner100.illum.io
nc -zv -w 5 partner100.illum.io 443
ip route show type blackhole
```

The name resolves, the connection fails, and there are **blackhole** routes for the PCE's addresses. Remove them and test again:

```run
ip route flush type blackhole
nc -zv -w 5 partner100.illum.io 443
```

**d) Cause 3: a package.** Run the pairing script again. This time the download works, but the install fails: **`Illumio Package installation .........FAILED`**, *See /var/log/illumio_install.log*. Read the log:

```run
grep -i "nothing provides\|needed by" /var/log/illumio_install.log | tail -5
```

**`nothing provides bind-utils needed by illumio-ven-...`** and **`Failed dependencies: bind-utils is needed by illumio-ven`**. `bind-utils` is the package that contains `dig` and `nslookup`: that's why they were missing. Try to install it:

```run
dnf install -y bind-utils
```

**`No match for argument: bind-utils`** / **`Error: Unable to find a match`**: dnf can't find the package at all, in any repository it's using. Where should it come from?

```run
dnf repolist --all | grep -i appstream
```

**appstream** is **disabled**, and that's where `bind-utils` comes from (`dnf list --installed bind-utils` on a healthy server shows `@appstream`). Enable it and install:

```run
dnf config-manager --set-enabled appstream
dnf install -y bind-utils
```

**e) Pair again.** Run the pairing script a third time. This time `INSTALLED_VERSION` matches `EXPECTED_VERSION`, the VEN services start, and it ends with **`VEN has been SUCCESSFULLY paired with Illumio`**. Refresh **Workloads**: lnx-02 is back, **Online**, with the `Support-Web` labels. **Events** show **`agent.activate`** *"VEN paired"* from lnx-02: the end of your timeline. Now generate the support report for your evidence package:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

It runs in the background; after a minute, `ls -l /opt/illumio_ven_data/reports/` shows `illumio-agent-report.tgz`. In **Settings → Troubleshoot → VEN Support Bundles** you'll see it for lnx-02, and an older one marked **lnx-02 (Unpaired)** if a report was made before the unpair (in the Part 3 warm-up, for example). The unpair deleted the reports on the workload, but the copies on the PCE survive, and that older one shows how lnx-02 looked **before** the case began.

**f) The case.** Three causes, each with its own evidence:

| # | Cause | Evidence |
|---|---|---|
| 1 | VEN unpaired (removed) on lnx-02 | `agent.deactivate` "VEN unpaired", Generated By lnx-02, and its time; `rpm -q illumio-ven` |
| 2 | Blackhole routes to the PCE | Pairing script can't connect; `nc` fails; `ip route show type blackhole` |
| 3 | AppStream disabled, `bind-utils` removed | Install fails on `bind-utils`; `dnf repolist --all` |

**Escalate?** No: every cause is a change made on the customer's server, not an Illumio defect. Send it back to the customer with the evidence and ask who made these changes, and when (a change ticket, a hardening script, a server build template?), so it doesn't happen again.

> [!IMPORTANT]
> **Remember:** when the customer says *"we tried X and it failed"*, run X yourself and read **where** it fails. And after every fix, run it again: one fix often just shows you the next problem.

**g) Close the ticket.** Open the **Support Pages** tab and click **INC-2007**:

1. **Case notes:** write each cause, its evidence and its fix, and your escalation decision.
2. **Status:** set it to **Resolved**.
3. Click **Check my fix**. A green **✅ PASS - ticket closed** bar means you're done.

</details>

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
