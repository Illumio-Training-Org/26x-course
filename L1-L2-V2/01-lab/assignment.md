---
slug: lab
id: pvzywlkvvvbf
type: challenge
title: Illumio L1/L2 Lab
teaser: Pair Illumio VENs on Linux and Windows, check they are healthy, then troubleshoot
  the most common VEN problems with CASE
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
        <li>Learn what the Illumio Console, the PCE and the VEN are</li>
        <li>Pair VENs on a Linux and a Windows workload</li>
        <li>Check that a VEN is healthy, from the Console and the command line</li>
        <li>Collect the evidence Illumio Support asks for: logs and support reports</li>
        <li>Troubleshoot the most common VEN problems, and write them up with CASE</li>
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
- id: du4kujiv1dn9
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: yyyee8huo0w5
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: 0x4cfpagfqt5
  title: win-01
  type: terminal
  hostname: win-01
- id: x18psdqi4dpu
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

**Day 1 is L1, Day 2 is L2.** Each day starts with a **fresh lab**: nothing from Day 1 is kept. Day 1 is fully guided. On Day 2 you work support tickets yourself, with a step-by-step walkthrough to fall back on.

**Your lab has two workloads** (servers), and a control machine:

| Tab | What it is |
|---|---|
| **Illumio** | A link to your own Illumio Console |
| **lnx-01** | A Linux server (Rocky Linux 9). You're logged in as `root` |
| **win-01** | A Windows server (PowerShell, prompt `PS C:\>`) |
| **CloudCLI** | The lab's control machine. You start and check support tickets here |

**Running commands**

- Blocks with a **▶ run** button run in the tab that's open. Click into the right tab first.
- Plain blocks are for you to copy and paste.
- `<name>` means *replace it, brackets included*: `scenario start <name>` becomes `scenario start T1`.
- Names are **case-sensitive**: `T1`, not `t1`.
- In the **win-01** tab, **Ctrl+C** doesn't clear the line: it adds stray characters (`╚`). Use **Esc** or **Backspace**.

**Your PCE** is `partner100.illum.io`. The commands in this lab already use it.

**Your case notes.** Keep a document open on your own computer (Notepad, Word, anything) for your notes. The lab is deleted at the end of each day, so anything you only keep in the lab is lost.

---

📘 Day 1 - L1 - Part 1: Meet Illumio
==========

**Why this matters:** you can't troubleshoot a product until you know its parts. Here are the four words you'll use all day.

| Word | What it means |
|---|---|
| **PCE** (Policy Compute Engine) | Illumio's central server. It keeps the list of workloads and works out their rules. Your PCE is `partner100.illum.io`, run by Illumio in the cloud |
| **Console** | The PCE's web page. It's what you open from the **Illumio** tab |
| **VEN** (Virtual Enforcement Node) | Illumio's agent: a small program installed on each server. It reports to the PCE and programs the server's own firewall |
| **Workload** | A server the PCE knows about. A server with a VEN is a **managed** workload |

The VEN and the PCE talk all the time. Every **5 minutes** the VEN sends a **heartbeat** ("I'm still here"). Almost every support case in this course comes down to one question: **why can't the VEN and the PCE talk to each other?**

---

**1) Open the Console**

Click the link at the top of this page, under **🔑 Console**. It logs you straight in.

---

**2) Look around**

You'll use these three pages all day. Open each one:

| Page | Where | What it shows |
|---|---|---|
| **Workloads** | **Servers & Endpoints → Workloads** | Every workload, and whether it's **Online** |
| **Pairing Profiles** | **Servers & Endpoints → Pairing Profiles** | The settings a new VEN is installed with |
| **Events** | **Settings → Troubleshoot → Events** | A history of what happened, and when. Click **Run** once: the list stays empty until you do |

> [!NOTE]
> **Why is there already so much in here?** To look like a real customer, your org is filled with a **simulated datacenter**: dozens of workloads, labels and policies, made by a tool called **Crystal**. Their policies are switched off, so they don't affect anything you do. **Your** two workloads are **lnx-01** and **win-01**. To find them in a long list, type the name in the search box at the top of **Workloads**.

---

**3) Enforcement modes**

A VEN is always in one of four **enforcement modes**. You only need to recognise them in this course:

| Mode | What the VEN does |
|---|---|
| **Idle** | Installed, but changes nothing and reports nothing |
| **Visibility Only** | Reports traffic to the PCE, blocks nothing |
| **Selective** | Blocks only what a Deny Rule says to block |
| **Full** | Blocks everything that no rule allows |

This lab only uses **Idle** and **Visibility Only**, so nothing is ever blocked. Writing rules and enforcing them is covered in other Illumio courses.

---

**4) Check the offline timer**

**Settings → Servers & Endpoints → Offline Timers → Server** tab. **Disconnect and Quarantine Timer** should show a **Custom timeout** of **5 minutes**. If it still says 1 hour, click **Edit → Disconnect and Quarantine Timer → Custom timeout → Wait Time `5` Minutes → Save**.

> [!IMPORTANT]
> **5 minutes is NOT the default. This lab sets it only to speed things up.** The real default for servers is **1 hour**, and that's what customers normally have. With the default, a VEN that has stopped talking to the PCE can still show **Online** in the Console for up to an hour. Always check the customer's Offline Timers before you trust the Console's **Online** / **Offline**.

---

📘 Day 1 - L1 - Part 2: Pair your first VEN (Windows)
==========

**Why this matters:** "pairing" is how every VEN starts its life. Most new-customer tickets are about it.

**Pairing** = installing the VEN on a server and registering it with the PCE. You don't download anything yourself: the Console gives you a **pairing script** to paste onto the server.

**1) Create the labels**

**Labels** are the tags that describe a workload. The PCE uses them, not names or IP addresses, to decide which rules apply. Open **Label Management → Labels** and check these exist. Click **Add** to create any that don't:

| Type | Value |
|---|---|
| Application | `support` |
| Environment | `Production` |
| Location | `lab` |

---

**2) Create a pairing profile**

**Servers & Endpoints → Pairing Profiles → Add**:

- Name: `Support-Lab`
- Enforcement: **Idle**
- Node Type: Server VEN
- Initial VEN Version: Current Default
- Labels: Application `support`, Environment `Production`, Location `lab`
- Uses Per Key: Unlimited Uses, Key Lifespan: 6 Hours

**Save**, then **Generate Key**.

> [!NOTE]
> **Why Idle?** On a Windows server, the VEN switches off Windows' own firewall rules as soon as it leaves **Idle**. Pairing in Idle is best practice: it gives the customer time to check their existing firewall rules first. You'll move both workloads to **Visibility Only** in Part 4.

---

**3) Pair win-01**

On the `Support-Lab` page, copy the **Windows** pairing script. Paste it into the **win-01** tab and press **Enter**. It takes a minute or two.

---

**4) Check it worked**

**Servers & Endpoints → Workloads**. Search for `win-01`, and refresh until it appears:

- **Connectivity**: Online
- **Enforcement**: Idle
- **Labels**: `support`, `Production`, `lab`

Then **Settings → Troubleshoot → Events** (click **Run**): an **`agent.activate`** event, *VEN paired*, **Generated By win-01**.

> [!IMPORTANT]
> **Remember:** a successful pairing shows in **three** places: the script's output on the server, **Workloads** (Online), and **Events** (`agent.activate`). When a customer says *"it paired"*, check all three.

---

📘 Day 1 - L1 - Part 3: Pair the Linux VEN (your first ticket)
==========

**Why this matters:** installs fail. Reading *why* is the most common L1 task there is.

A customer can't install the VEN on their Linux server. In this lab, `lnx-01` plays that server.

**1) Start the ticket.** In the **CloudCLI** tab:

```run
scenario start install
```

This makes lnx-01 behave like the customer's server. It prints the customer's message, **INC-1001**.

---

**2) Reproduce it**

Copy the **Linux** pairing script from `Support-Lab` and paste it into the **lnx-01** tab. It ends with:

```
Illumio Package installation .........FAILED
Workload has FAILED pairing with Illumio
See /var/log/illumio_install.log for more details
```

The script only tells you *that* it failed. The **install log** tells you *why*. In the **lnx-01** tab:

```run
tail -30 /var/log/illumio_install.log
```

Near the end, find these lines:

```
Problem: package illumio-ven-... requires libnfnetlink.so.0()(64bit), but none of the providers can be installed
  - package libnfnetlink-... from baseos is filtered out by exclude filtering
error: Failed dependencies:
        libnfnetlink.so.0()(64bit) is needed by illumio-ven-...
```

> [!IMPORTANT]
> **What the log is telling you:**
> - The VEN needs a library, **`libnfnetlink.so.0`**, and it isn't installed.
> - The package that has it, **`libnfnetlink`**, *is* available from Rocky Linux (`baseos`).
> - But Linux's package installer (**dnf**) **won't install it**: it's *filtered out by exclude filtering*. Something in dnf's settings tells it to skip this package.
>
> So this isn't an Illumio fault. The customer's server settings stop a library the VEN needs from installing.

---

**3) Check Illumio's own list**

Illumio publishes the packages each OS needs: [VEN OS Support and Package Dependencies](https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html). Open it and find Rocky Linux 9: `libnfnetlink` is on the list.

This page is the first place to look for any install failure.

---

**4) Fix it**

dnf's settings are in `/etc/dnf/dnf.conf`. Look for the `exclude=` line:

```run
cat /etc/dnf/dnf.conf
```

Remove that line, then install the package:

```run
sed -i '/^exclude=libnfnetlink/d' /etc/dnf/dnf.conf
dnf install -y libnfnetlink
```

Now paste the **Linux** pairing script again. This time it ends with **`VEN has been SUCCESSFULLY paired with Illumio`**.

---

**5) Check it.** In the **CloudCLI** tab:

```run
scenario check install
```

**PASS** means lnx-01 has the library and its VEN is paired and online.

> [!IMPORTANT]
> **Remember:** when an install fails, read **`/var/log/illumio_install.log`**, not just the script's last line. Then compare what it asks for with Illumio's package dependencies page.

Write down in your notes what failed, the log line that told you why, and what you changed. You'll turn it into a proper case in Part 5.

---

📘 Day 1 - L1 - Part 4: Is the VEN healthy?
==========

**Why this matters:** "is it working?" is the first question on every ticket. You need to answer it from the Console **and** from the server.

**1) Move both workloads to Visibility Only**

**Servers & Endpoints → Workloads**. Search for `-01` to show just your two workloads. Tick the boxes next to **lnx-01** and **win-01**, open the **Enforcement** menu above the list, and choose **Visibility Only**. Confirm.

The VENs now report traffic but still block nothing.

---

**2) Read the workload page**

Click **lnx-01** to open it. Find:

| Field | Healthy value | What it tells you |
|---|---|---|
| **Connectivity** | Online | The PCE is hearing heartbeats |
| **Policy Sync** | Active | The VEN has the latest rules from the PCE |
| **Last Heartbeat Received** | A few minutes ago at most | When the VEN last checked in |
| **VEN version**, **OS** | | You'll need both for every case |

Do the same for **win-01**.

---

**3) Check your setup.** In the **CloudCLI** tab:

```run
check-setup
```

**PASS** means both workloads are paired, Online, labelled and in Visibility Only. If it says **FAIL**, it lists what to fix.

---

**4) The VEN command line (Linux)**

The VEN has its own command, `illumio-ven-ctl`. In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl version
```

```run
/opt/illumio_ven/illumio-ven-ctl status
```

`status` lists the VEN's services. Each should say **running**. `Agent State` is the enforcement mode: **illuminated** is the VEN's word for **Visibility Only**.

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

`connectivity-test -v` checks the VEN can reach the PCE. It shows `partner100.illum.io 204 pass` and a **Last Successful HB** (heartbeat) time.

> [!NOTE]
> Always use **`-v`**. Without it, a pass prints **nothing at all**, which proves nothing in a case note.

---

**5) The VEN command line (Windows)**

In the **win-01** tab. The `&` runs a program whose path has spaces in it:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' connectivity-test -v
```

On Windows, `connectivity-test -v` lists **each** PCE address on its own line (`[0] ... 204 pass`, `[1] ... 204 pass`).

---

📘 Day 1 - L1 - Part 5: Collect evidence and write a case
==========

**Why this matters:** when a case goes to Illumio Support, the evidence you collect decides how fast it gets solved.

**1) Where the logs are**

| | Linux | Windows |
|---|---|---|
| VEN logs | `/opt/illumio_ven_data/log/` | `C:\ProgramData\Illumio\log\` |
| Main files | `platform.log`, `agentmgr.log` | `platform.log`, `agentmgr.log` |
| Install log | `/var/log/illumio_install.log` | |

Look at the newest lines of the Linux log, in the **lnx-01** tab:

```run
tail -20 /opt/illumio_ven_data/log/agentmgr.log
```

> [!NOTE]
> A healthy VEN logs some ERROR and WARNING lines too, for example `FIPS is not enabled`. Look for errors that **start when the problem started**. An error that was there all along is background noise.

---

**2) Make a support report**

A **support report** is the VEN's logs, settings and the server's details (routes, DNS, OS) in one file. It's the first thing Illumio Support asks for. In the **lnx-01** tab:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

It runs in the background. After a minute or so:

```run
ls -l /opt/illumio_ven_data/reports/
```

You'll see `illumio-agent-report.tgz`. Each new report replaces the last one on the server.

---

**3) Find it in the Console**

The VEN also **uploads** each report to the PCE. **Settings → Troubleshoot → VEN Support Bundles**: your lnx-01 report is listed, with a **Download** button. So you, or Illumio Support, can fetch it without logging in to the customer's server.

> [!IMPORTANT]
> **Remember:** before asking a customer for logs, look in **VEN Support Bundles** first. The evidence may already be there.

---

**4) CASE: how a support case is written**

Every case in this course is written up with **CASE**:

| | Step | Questions to answer |
|---|---|---|
| **C** | **Capture** | What did the customer report, in their words? When did it start? Which server, OS and VEN version? |
| **A** | **Assign** | What type of case is it (see below)? Is something broken, or is it a setting? |
| **S** | **Support** | What did you check, and what did it show? Exact error text and log lines. The cause, and the fix |
| **E** | **Escalate** | Is it fixed? If not, what goes to Illumio Support, and is the evidence complete? |

**Case types** tell you which evidence to collect:

| Case type | Typical report | Evidence to collect |
|---|---|---|
| **VEN** | Pairing fails, a workload goes Offline, the VEN won't start | OS and version, VEN version, exact error text, log lines, `status` and `connectivity-test -v` output, a **support report**, times |
| **Console** | A page shows an error or wrong data, a setting won't save | Screenshots, a **HAR file** (step 6), the browser and its version, the date and time, the page's address |
| **Other** | Licensing, user access, questions | A clear description, screenshots, what's already been tried |

---

**5) Write up INC-1001**

Copy this into your notes document and fill it in for the install you fixed in Part 3:

```
INC-1001 - lnx-01
C - Capture:
A - Assign:
S - Support:
E - Escalate:
```

<details>
<summary><b>Suggested answer</b> (open when you've written yours)</summary>

```
INC-1001 - lnx-01
C - Capture:  VEN install fails on lnx-01 (Rocky Linux 9) when running the
              Console pairing script. New install. Profile Support-Lab.
A - Assign:   VEN case, installation. A setting on the customer's server,
              not an Illumio fault.
S - Support:  /var/log/illumio_install.log: "requires libnfnetlink.so.0",
              "filtered out by exclude filtering". /etc/dnf/dnf.conf had
              exclude=libnfnetlink*. Removed it, installed libnfnetlink,
              re-paired: SUCCESSFULLY paired, Online. Support report made.
E - Escalate: No. Fixed. Ask the customer who added the exclude and why.
```

Copy **exact** error text, not a summary like "the install broke". Exact text lets the next engineer, or Illumio Support, search for it.

</details>

---

**6) Console evidence: Policy Check and a HAR file**

INC-1001 was a **VEN** case. When the **Console itself** seems wrong (a page shows an error, or a setting won't save), Illumio Support asks for a **HAR file**: a recording of every request a Console page made, and the answers it got. You'll make one on the **Policy Check** page.

**a) Policy Check.** Open **Settings → Troubleshoot → Policy Check**. It answers *"what do the rules say about this connection?"*, without sending any traffic:

- **Source:** Workloads: `lnx-01`
- **Destination:** Workloads: `win-01`
- **Destination Port and Protocol:** `3389 TCP`
- Click **Check**.

Read the **Result** banner, and the **Match Rules** counts below it (Override Deny, Allow and Deny rules). You haven't written any rules, so there's nothing in your policy for this connection. Policy Check tells you what policy *should* do; it doesn't prove what actually happened on the network.

**b) Open the tools.** Stay on the **Policy Check** page. In **that same browser tab**, open **Developer Tools** (F12, or Cmd+Option+I on a Mac) and click **Network**. It only records the tab you open it in.

**c) Get ready to record.** Follow the line for your browser:

- **Chrome:** tick **Keep log** (called **Preserve log** in some versions), click **All**, then click **⊘** to clear the list.
- **Firefox:** click the **cog ⚙** at the right-hand end of the Network toolbar and tick **Persist Logs**. Click **All**, then click the **bin** to clear the list.

**d) Record.** Click **Check** again. A lot of requests appear, even hundreds: most are the Console's own background traffic.

**e) Save the HAR file:**

- **Chrome:** click the **down arrow ⤓** in the Network toolbar, then **Save**.
- **Firefox:** click the **cog ⚙** → **Save All as HAR**.

**f) Find your check.** Type this in the **filter** box at the top of the Network tab:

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

📘 Day 1 - L1 - Part 6: Break it yourself
==========

**Why this matters:** you'll make two very common faults yourself, see exactly what each looks like, then fix it. When a customer reports one, you'll recognise it.

Both tests use **win-01**. Do them in order.

| # | Test | The sign to remember |
|---|---|---|
| 1 | **DNS failure**: the PCE name points at the wrong address | **Wrong** address, connection times out |
| 2 | **Stopped VEN**: the VEN's services are stopped | An `agent.goodbye` event, still Online for about 15 min |

---

### Test 1: DNS failure (win-01)

*Customer: "The server can't reach the Illumio Console."* Work in the **win-01** tab.

**1) Set the PCE name:**

```run
$P = "partner100.illum.io"
```

**2) Check the normal state.** The PCE's real address, and **TcpTestSucceeded True**:

```run
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**3) Break it.** Add a line to the Windows **hosts** file. It points the PCE name at `192.0.2.10`, an address that never answers:

```run
$h = "$env:SystemRoot\System32\drivers\etc\hosts"
Add-Content -Path $h -Value "`r`n192.0.2.10`t$P" -Encoding ascii
Clear-DnsClientCache
```

**4) Look at it.** Test again (it takes about 20 seconds):

```run
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

**RemoteAddress** is now **192.0.2.10**, the wrong address, and **TcpTestSucceeded** is **False**.

Check the VEN itself:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

Every service is still **Running**. The VEN is fine; it just can't reach the PCE.

Read the VEN logs:

```run
Select-String -Path C:\ProgramData\Illumio\log\*.log -Pattern 'connect|heartbeat|Timeout' | Select-Object -Last 10
```

You'll see `DIRECT connection failed`, `Timeout was reached` and `Failed to PUT .../heartbeat (internal error 28)`. Error 28 means the connection **timed out**. **No errors yet?** They can take up to 5 minutes: wait a minute and run it again.

**5) Watch the Console.** Within about 5 minutes, win-01 shows **Offline** in **Workloads**. (Only because this lab's offline timer is 5 minutes. With the default, it would stay Online for up to an hour.)

**6) Fix it and prove it.** Remove the line, then test again. You should see a real address and **True**:

```run
(Get-Content $h) | Where-Object { $_ -notmatch '192.0.2.10' } | Set-Content $h -Encoding ascii
Clear-DnsClientCache
Test-NetConnection $P -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

Restart the VEN so it reconnects now, then refresh **Workloads** after about a minute: **Online**.

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' restart
```

> [!IMPORTANT]
> **Remember:** the logs only say *timed out*, never *DNS*. What proves DNS is the **wrong address** in `Test-NetConnection`.
> **Wrong address = DNS. Right address but no connection = network or firewall.**

---

### Test 2: Stopped VEN (win-01)

*Customer: "We stopped the VEN, but the Console still shows it Online."* Work in the **win-01** tab.

**1) Break it.** Stop the VEN:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' stop
```

**2) Look at it on the server:**

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status
```

The services show **Stopped**. `Agent State: illuminated` is still there: it's the last mode the VEN recorded, **not** a health check. A customer who sends you *"Agent State: illuminated"* hasn't proved the VEN is running. Read the service lines.

**3) Look at the Events.** **Settings → Troubleshoot → Events**, click **Run**, and find the newest **`agent.goodbye`** event (*Workload shutdown*), **Generated By win-01**. A stopped VEN tells the PCE it's going. Note the time.

**4) Look at Workloads.** win-01 still shows **Online**, even though its VEN is stopped.

> [!IMPORTANT]
> **⏱️ win-01 stays Online for about 15 minutes. You don't need to wait: go to step 5.**
>
> **Why?** The VEN said goodbye, so it might just be rebooting. The PCE waits for the **Decommission and IP Cleanup Timer** (15 minutes by default) before it shows **Offline**.

**5) Fix it.** Start the VEN:

```run
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' start
```

> [!IMPORTANT]
> **Remember:** two different timers decide when the Console shows **Offline**:
>
> | How the VEN goes quiet | Timer | In this lab |
> |---|---|---|
> | It can't reach the PCE (Test 1): heartbeats just stop | Disconnect and Quarantine | 5 min (lab setting; the default is 1 hour) |
> | It's stopped or shut down (Test 2): it says `agent.goodbye` | Decommission and IP Cleanup | about 15 min (default) |

---

**Day 1 complete.** Check your notes are saved on your own computer. Then, when your instructor says so, close the lab: click **Next** at the bottom of this page.

---

📗 Day 2 - L2 - Part 1: Set up your lab again
==========

Today's lab is new, so pair both workloads again. It's quicker the second time: there's no install fault today.

**1) Labels and pairing profile.** Repeat **Day 1 Part 2, steps 1 and 2**: create the labels, then the `Support-Lab` profile (Idle), and **Generate Key**.

**2) Pair both.** Paste the **Windows** pairing script into the **win-01** tab, and the **Linux** pairing script into the **lnx-01** tab.

**3) Visibility Only.** In **Workloads**, tick both, **Enforcement → Visibility Only**.

**4) Offline timer.** Check it's **5 minutes** (Day 1 Part 1, step 4).

**5) Check your setup.** In the **CloudCLI** tab:

```run
check-setup
```

Carry on when it says **PASS**.

---

**How Day 2 works**

Each ticket starts with a command in **CloudCLI** that breaks something, like a customer's server would be. You find the cause and fix it, then check your fix:

```
scenario start <name>
scenario check <name>
```

Every ticket has **Clues** (use as few as you can) and a **🔓 Walkthrough** (open it if you're stuck). Write each ticket up with **CASE** in your notes document.

**The three things a VEN needs to talk to the PCE**, in this order. Check them in order: the first one that fails is your cause.

| Step | What the VEN needs | Linux | Windows |
|---|---|---|---|
| 1 | **Name:** the PCE name gives the PCE's real address | `getent hosts partner100.illum.io` | `Resolve-DnsName partner100.illum.io` |
| 2 | **Port:** it can connect to that address on **TCP 443** | `nc -zv -w 5 partner100.illum.io 443` | `Test-NetConnection partner100.illum.io -Port 443` |
| 3 | **Certificate:** it trusts the PCE's certificate | `openssl s_client` (INC-2003) | |

**When a tab stops responding.** Some faults cut a server's tab. The server is still there: reach it from **CloudCLI** over SSH. The first time, SSH asks whether to trust the server: type `yes`.

- Linux: `ssh lnx-01` (the prompt changes to `root@lnx-01`)
- Windows: `ssh instruqt@win-01`, then type `powershell` if the prompt is `C:\Users\instruqt>`

Type `exit` to go back to CloudCLI.

---

📗 Day 2 - L2 - Part 2: The VEN can't reach the PCE
==========

Two tickets on two different servers. **Start both now**, in the **CloudCLI** tab, then work **INC-2001 first**. By the time you finish it, win-01's outage will be over, and INC-2002 is an investigation of what happened.

```run
scenario start T1
scenario start T2
```

---

### Ticket INC-2001 (lnx-01)

*Customer: "lnx-01 stopped talking to the Illumio Console after last night's change window."*

**What you know:** lnx-01 was Online before the change window. Within about 5 minutes the Console shows it **Offline**.

**Your task:** check the three steps in order (name, port, certificate), find which one is broken and why, and fix it.

**Clues** (use as few as you can):
1. Step 1: does the name give the PCE's real address?
2. Step 2: if the name is fine but the port test fails, something on lnx-01's **path** stops the traffic.
3. A "change window" often means someone changed the network: look at lnx-01's **routes** (`ip route`).

**Check your fix** (CloudCLI): `scenario check T1`

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-01** tab.

**a) Step 1, the name.** It gives the PCE's real addresses: the name is fine.

```run
getent hosts partner100.illum.io
```

**b) Step 2, the port.** It fails at once (`Invalid argument`): something on lnx-01 stops the traffic before it leaves. The VEN's own test agrees: **Failed connectivity test with PCE**.

```run
nc -zv -w 5 partner100.illum.io 443
/opt/illumio_ven/illumio-ven-ctl connectivity-test
```

**c) Find it.** List the routes. Each PCE address has a **blackhole** route: lnx-01 throws away anything sent to it. Someone added these in the change window.

```run
ip route
```

On a real ticket, don't just delete them: tell the customer which routes break the VEN and ask who added them.

**d) Fix it.** Remove the blackhole routes, then test the port again. It should say **Connected**:

```run
ip route flush type blackhole
nc -zv -w 5 partner100.illum.io 443
```

**e) Bring the VEN back now**, and prove it:

```run
/opt/illumio_ven/illumio-ven-ctl restart
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

`partner100.illum.io 204 pass`, and a **Last Successful HB** time. Refresh **Workloads**: lnx-01 is **Online** within about a minute.

**f) Check your fix** (CloudCLI):

```run
scenario check T1
```

> [!IMPORTANT]
> **Remember:** right address but the port fails = the **path**, not DNS. On the server, check its **routes**, then ask about firewalls and proxies between it and the PCE.

</details>

**CASE notes:** which step failed, the routes you found, how you fixed it.

---

### Ticket INC-2002 (win-01)

*Customer: "win-01 dropped off the Illumio Console this morning and came back by itself. We can't see why. Did the VEN fail?"*

**What you know:** win-01 may still be **Offline**, or already back **Online**. It doesn't matter: **Events** keeps the history. Work in the **Console** only. During the outage nobody can log in to win-01 (its tab stops responding too), which is how many real tickets start.

**Your task:** fill in this timeline from **Settings → Troubleshoot → Events**, and decide whether the VEN failed.

| | Time | Event |
|---|---|---|
| 1 | | The PCE marked win-01 **offline** |
| 2 | | Did win-01 say **goodbye** just before that? |
| 3 | | win-01 back **online** (or still offline now) |
| 4 | | **Conclusion:** did the VEN fail? What should the customer check? |

**Clues** (use as few as you can):
1. Click **Run** once to load the list. The newest events are at the top. **Open** a System event to see which workload it's about. *VEN missed a few heartbeats* events list many simulated workloads at once: look for win-01 inside.
2. A VEN that is stopped says goodbye first: an **`agent.goodbye`** event (Day 1, Test 2). Is there one from win-01 just **before** it went offline?
3. No goodbye means the VEN simply stopped checking in: the network or the whole server went away.

**Check your fix** (CloudCLI): `scenario check T2`. It passes once win-01 is **Online** again, up to about 15 minutes after the ticket started.

<details>
<summary><b>🔓 Walkthrough: step-by-step investigation</b> (open if you're stuck, or to check your work)</summary>

**a) When did win-01 go offline? (row 1)**

1. Open **Settings → Troubleshoot → Events** and click **Run**.
2. Find **`system_task.agent_offline_check`**, *VEN marked offline*, **Generated By System**, after you started the ticket.
3. You'll probably see **two**: one for **lnx-01** (INC-2001) and one for **win-01**. Click each event's name and look under **Resource Change** for `workload.hostname = 'win-01'` and **`Online: No`**.
4. Note its **Timestamp**.

> [!NOTE]
> The PCE marks a VEN offline 5 minutes (in this lab) after its **last heartbeat**. So the real outage started up to 5 minutes **before** row 1.

**b) Did win-01 say goodbye? (row 2)** Look for **`agent.goodbye`** **Generated By win-01** just before row 1. There isn't one. (A goodbye from **lnx-01** is your own VEN restart in INC-2001: ignore it.) **No goodbye means the VEN wasn't stopped. It lost contact.**

**c) When did it come back? (row 3)** Look for **`workload.online`**, **Generated By win-01**. Not there yet? win-01 is still offline: wait a few minutes and click **Refresh**. Nobody touched win-01: the VEN reconnected by itself.

**d) Conclusion (row 4)**

| Question | Answer |
|---|---|
| Did the VEN fail? | **No.** It lost contact, then reconnected by itself |
| What was the cause? | A **network or server outage** on the customer's side |
| What should the customer check? | win-01's **network connection**, and its **Windows event log** for that time |

**e) Check your fix** (CloudCLI):

```run
scenario check T2
```

> [!IMPORTANT]
> **Remember:** **goodbye** = the VEN was stopped (or the server shut down cleanly). **No goodbye** = it went silent: the network or the server. Events tell you which, even after it's back and even when you can't log in.

</details>

**CASE notes:** your timeline, your conclusion, and what you'd ask the customer to check.

---

📗 Day 2 - L2 - Part 3: The VEN itself
==========

Two tickets, both on **lnx-01**. Do them one at a time, in order.

### Ticket INC-2003 (lnx-01)

*Customer: "lnx-01 was restored from an old snapshot this morning and now the VEN can't connect."*

Start the ticket in the **CloudCLI** tab:

```run
scenario start T3
```

**What you know:** the VEN was working. Since the restore it can't connect, and the Console shows lnx-01 **Offline** within about 5 minutes. You don't need to wait for that: start now.

> [!IMPORTANT]
> **Work this ticket from CloudCLI over SSH:** type `ssh lnx-01`. Whatever broke the VEN also stops the lnx-01 tab reconnecting.

**Your task:** check the three steps in order, find the cause, fix it.

**Clues** (use as few as you can):
1. If the name and port are fine, test the certificate (step 3).
2. Read `platform.log`: what does it say about the certificate, and what **dates** are on the log lines?
3. A certificate can be valid and still look "expired" to a server. What does a restored snapshot often get wrong?

**Useful** (on lnx-01):
- `openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify`: step 3, the certificate
- `grep -iE "certif|ssl|expired" /opt/illumio_ven_data/log/platform.log | tail -5`: certificate errors in the VEN log
- `date` and `timedatectl`: the clock, and whether time sync is on

**Check your fix** (CloudCLI, after `exit`): `scenario check T3`

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

In **CloudCLI**:

```run
ssh lnx-01
```

**a) Steps 1 and 2 are fine.** The name gives a real address, and the port connects:

```run
getent hosts partner100.illum.io
nc -zv -w 5 partner100.illum.io 443
```

**b) Step 3, the certificate:**

```run
openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify
```

`Verify return code: 10 (certificate has expired)`. The PCE's certificate is fine, so look at the other side of the check: the server's clock.

**c) The logs:**

```run
grep -iE "certif|ssl|expired" /opt/illumio_ven_data/log/platform.log | tail -5
```

`certificate has expired (10)`, and the log lines are dated **years in the future**.

**d) The clock:**

```run
date
timedatectl
```

About **3 years ahead**, `System clock synchronized: no`, `NTP service: inactive`. Time sync was switched off, so the wrong clock was never corrected.

**e) Fix it.** Turn time sync back on and correct the clock. If `date` isn't today yet, wait 10 seconds and run `chronyc makestep` again:

```run
systemctl enable --now chronyd
timedatectl set-ntp true
chronyc makestep
date
```

**f) Prove it.** The certificate check now says `Verify return code: 0 (ok)`. Restart the VEN so it reconnects, then leave lnx-01:

```run
openssl s_client -connect partner100.illum.io:443 -servername partner100.illum.io </dev/null 2>&1 | grep -i verify
/opt/illumio_ven/illumio-ven-ctl restart
exit
```

Refresh **Workloads**: lnx-01 is **Online** within about a minute. The lnx-01 tab works again too.

**g) Check your fix** (CloudCLI):

```run
scenario check T3
```

> [!IMPORTANT]
> **Remember:** "certificate has expired" when the certificate is fine means **check the clock first**. Log times in the future are the giveaway.

</details>

**CASE notes:** the certificate error, the wrong date, how you fixed it.

---

### Ticket INC-2004 (lnx-01)

*Customer: "Changes aren't reaching lnx-01 any more, and we think the VEN has stopped."*

Start the ticket in the **CloudCLI** tab:

```run
scenario start T4
```

**What you know:** lnx-01 will probably stay **Online** in the Console the whole time you work on it. A stopped VEN says goodbye, so the PCE waits about 15 minutes (Day 1, Test 2). Don't rule out a stopped VEN just because the Console says Online.

**Your task:** find the cause, and fix it so it **stays** fixed after a reboot.

**Clues** (use as few as you can):
1. Before checking the path to the PCE, check the VEN itself. Is it running?
2. In **Events**, look for an event from lnx-01 saying it was shutting down.
3. Starting the VEN fixes it **now**. Will it start again after the next reboot?

**Useful** (in the **lnx-01** tab):
- `/opt/illumio_ven/illumio-ven-ctl status`: are the VEN's services running?
- `systemctl is-enabled illumio-ven`: will the VEN start after a reboot?

**Check your fix** (CloudCLI): `scenario check T4`

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-01** tab.

**a) Is the VEN running?**

```run
/opt/illumio_ven/illumio-ven-ctl status
```

The services are **stopped**.

**b) The Console.** **Events** (click **Run**) shows **`agent.goodbye`** from lnx-01. That's why **Workloads** still says Online: the 15-minute timer hasn't run out.

**c) Will it come back by itself?**

```run
systemctl is-enabled illumio-ven
```

**disabled**: someone stopped the VEN **and** turned off its start at boot. Starting it alone would only fix it until the next reboot.

**d) Fix it.** Turn on its start at boot, start it, and check:

```run
systemctl enable illumio-ven
/opt/illumio_ven/illumio-ven-ctl start
/opt/illumio_ven/illumio-ven-ctl status
systemctl is-enabled illumio-ven
```

All services **running**, and **enabled**. Your proof it's talking to the PCE again:

```run
/opt/illumio_ven/illumio-ven-ctl connectivity-test -v
```

**e) Check your fix** (CloudCLI):

```run
scenario check T4
```

> [!IMPORTANT]
> **Remember:** check the VEN is **running** before you test the network. And check it's **enabled** at boot: a VEN that's running but disabled is a ticket waiting for the next reboot.

</details>

**CASE notes:** when the VEN stopped (the goodbye's time), that it was disabled at boot, and how you fixed it.

---

📗 Day 2 - L2 - Part 4: A complete case
==========

One last ticket. Work it **on your own**, from Capture to Escalate. It has **more than one cause**: fixing one shows you the next.

### Ticket INC-2005 (lnx-01)

*Customer: "lnx-01 has vanished from the Illumio Console. Our admin ran the pairing script again and it fails. We need it back today."*

**Before you start:** lnx-01 must be **Online**, with INC-2001, INC-2003 and INC-2004 fixed.

Start the ticket in the **CloudCLI** tab:

```run
scenario start T5
```

**What you know:** the customer's admin has already tried the obvious fix (the pairing script) and it didn't work. Don't take their word for it: check each step yourself.

**Your task:** find **every** cause, fix them, get lnx-01 paired and **Online** again, and make a **support report** for the evidence.

**Clues** (use as few as you can):
1. Start in the Console. Is lnx-01 there at all? What do **Events** say lnx-01 did, and when?
2. Run the `Support-Lab` **Linux** pairing script yourself and read **where** it fails. Each failure is one cause.
3. `dig` and `nslookup` are missing on lnx-01. Why might that be, and what else might be missing?

**Useful** (in the **lnx-01** tab):
- `rpm -q illumio-ven`: is the VEN installed?
- `nc -zv -w 5 partner100.illum.io 443` and `ip route`: can lnx-01 reach the PCE?
- `dnf repolist --all | grep -i appstream`: is a package source switched off?

**Check your fix** (CloudCLI): `scenario check T5`

<details>
<summary><b>🔓 Walkthrough: step-by-step fix</b> (open if you're stuck, or to check your work)</summary>

Work in the **lnx-01** tab.

**a) The Console.** **Workloads**: lnx-01 is **gone**. In **Events** (click **Run**), find **`agent.deactivate`**, *VEN unpaired*, **Generated By lnx-01**. Note the time: it's the start of your timeline.

**b) Cause 1: the VEN has been removed.**

```run
rpm -q illumio-ven
```

`package illumio-ven is not installed`. Unpairing removes the VEN, so it has to be paired again.

**c) Cause 2: the path.** Run the **Linux** pairing script from `Support-Lab`. It fails at the first step, downloading the VEN: **`curl: (7) Couldn't connect to server`**. Check the port, then the routes:

```run
nc -zv -w 5 partner100.illum.io 443
ip route show type blackhole
```

**Blackhole** routes again (as in INC-2001). Remove them:

```run
ip route flush type blackhole
```

**d) Cause 3: a package.** Run the pairing script again. The download works, but the install fails: **`Illumio Package installation .........FAILED`**. Read the install log:

```run
grep -i "nothing provides\|needed by" /var/log/illumio_install.log | tail -5
```

**`nothing provides bind-utils needed by illumio-ven-...`**. `bind-utils` is the package that has `dig` and `nslookup`: that's why they were missing. Try to install it:

```run
dnf install -y bind-utils
```

**`No match for argument: bind-utils`**: dnf can't find it anywhere. Where should it come from?

```run
dnf repolist --all | grep -i appstream
```

**appstream** is **disabled**, and that's where `bind-utils` comes from. Switch it back on and install:

```run
dnf config-manager --set-enabled appstream
dnf install -y bind-utils
```

**e) Pair again.** Run the pairing script a third time: **`VEN has been SUCCESSFULLY paired with Illumio`**. Refresh **Workloads**: lnx-01 is back, **Online**. Then make the support report:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

**f) Check your fix** (CloudCLI), after a minute for the report:

```run
scenario check T5
```

**g) The case.** Three causes, each with its own evidence:

| # | Cause | Evidence |
|---|---|---|
| 1 | VEN unpaired on lnx-01 | `agent.deactivate` from lnx-01, and its time; `rpm -q illumio-ven` |
| 2 | Blackhole routes to the PCE | Pairing script can't connect; `nc` fails; `ip route show type blackhole` |
| 3 | AppStream switched off, `bind-utils` removed | Install fails on `bind-utils`; `dnf repolist --all` |

**Escalate?** No: every cause is a change made on the customer's server, not an Illumio fault. Send the evidence back to the customer and ask who made these changes, so it doesn't happen again.

> [!IMPORTANT]
> **Remember:** when the customer says *"we tried X and it failed"*, run X yourself and read **where** it fails. After every fix, run it again: one fix often shows you the next problem.

</details>

**CASE notes:** write the full case: each cause, its evidence, its fix, and your escalation decision. Review it with your instructor.

---

**Day 2 complete.** Check your notes are saved on your own computer. Then, when your instructor says so, close the lab: click **Next** at the bottom of this page.

---

🛠️ Advanced
===

> [!WARNING]
> These commands are only for use in troubleshooting, if required by the instructor.

All in the **CloudCLI** tab.

To show the lab's credentials:

```run
. /root/.pce-sa-key
echo "PCE:                  $AUTOACCOUNT_PCE_FQDN"
echo "Org ID:               $AUTOACCOUNT_ORG_ID"
echo "API key:              api_$AUTOACCOUNT_APIKEY_ID"
echo "API secret:           $AUTOACCOUNT_APIKEY_SECRET"
echo "Service-account key:  $SA_KEY_USER (role $SA_ROLE)"
echo "Service-account secret: $SA_KEY_SECRET"
```

To test SSH from CloudCLI to both workloads (the `scenario` tool needs it):

```run
vm-ssh-test
```

If win-01 fails, check the boot log `C:\l1l2-setup.log` in the win-01 tab, then reset the key file's permissions there:

```run
icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant Administrators:F /grant SYSTEM:F
```

To list the tickets, or undo one: `scenario list`, `scenario reset <name>`.
