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
        <li>VEN Troubleshooting</li>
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
  hostname: linux-vm
  cmd: bash
- id: aceuabg3w2wi
  title: Windows
  type: terminal
  hostname: windows-vm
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

- Name: `VEN Pairing`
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

**Servers and Endpoints → Workloads**. Click **Select Properties to Filter**, choose **Name**, type `-vm` and press **Enter**.

Your workloads are **linux-vm** (the **Linux** tab) and **windows-vm** (the **Windows** tab).

---

**5) Add the Roles**

**Servers and Endpoints → Workloads**. Select each workload individually (tick its box), click **Edit Labels** and add the following:

- **linux-vm**: Role `Web`
- **windows-vm**: Role `db`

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
- Services: `telnet`, `netbios`, `vnc`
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

Move both workloads, linux-vm and windows-vm, to **Selective**.

---

📘 L1 - Workloads and VEN States
==========

**1) Check your VENs in the Console**

**Servers and Endpoints → Workloads** (keep the `-vm` filter). For **linux-vm** and **windows-vm**, check:

- **Connectivity**: **Online**
- **Enforcement**: **Selective**
- **Policy Sync**: **Active**

---

**2) Connection checks**

The VEN must reach the PCE on **TCP 443**.

In the **Linux** tab, check the port:

```run
timeout 5 bash -c "</dev/tcp/partner100.illum.io/443" && echo "443 OPEN" || echo "443 BLOCKED"
```

`443 OPEN` means port 443 is open.

In the **Windows** tab, check the port:

```run
Test-NetConnection partner100.illum.io -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

`TcpTestSucceeded : True` means port 443 is open.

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

**a) From the Console.** **Servers and Endpoints → Workloads → VENs** tab, click **linux-vm** in the **Name** column, then click **Generate Support Bundle**.

**b) From the command line.** In the **Linux** tab:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

Then find it in the Console: **Settings → Troubleshoot → VEN Support Bundles**.

---


📗 L2 - PLAN Sprint
==========

In today's sprint you will encounter an issue with the installation of the VEN.

**1) Set up the customer's problem**

Before you pair anything, in the **CloudCLI** tab:

```run
scenario start install
```

---

**2) Create the pairing profile**

Repeat **L1 - PLAN Sprint**, step 1: profile `VEN Pairing`, with the new Location label `iah`.

---

**3) Pair the Windows workload**

Repeat **L1 - PLAN Sprint**, step 2. windows-vm pairs as before.

---

**4) Pair the Linux workload**

Repeat **L1 - PLAN Sprint**, step 3. This time it ends with `Illumio Package installation ...FAILED`.

---

**5) Work through the fix (CASE)**

Run the commands in the **Linux** tab.

**a) CAPTURE.** Collect information: the exact error, the OS and version, the VEN version, the time, new install or reinstall.

```run
cat /etc/os-release
```

```run
tail -30 /var/log/illumio_install.log
```

**b) ASSIGN.** What type of case is it: UI, VEN, Policy or Other? Install, pairing or activation? Break/fix or the customer's configuration?

**c) SUPPORT.**

- Check the pairing profile: **Servers and Endpoints → Pairing Profiles → VEN Pairing** (labels, enforcement, key uses and lifespan).
- Check the error against the [VEN package dependencies](https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html) page.
- Take two screenshots: the FAILED output, and the pairing script.
- Find and fix the cause:

```run
cat /etc/dnf/dnf.conf
```

Note the line `exclude=libnfnetlink*`. It tells Linux never to install **libnfnetlink**, a library the VEN needs, so the VEN package can't install. Remove that line and install the library:

```run
sed -i '/^exclude=libnfnetlink/d' /etc/dnf/dnf.conf
dnf install -y libnfnetlink
```

- Run the pairing script again, and check linux-vm is **Online**.
- Generate a support report:

```run
/opt/illumio_ven/illumio-ven-ctl gen-supportreport -y
```

**d) ESCALATE?** Does this case need Illumio Support? What would the escalation package contain if the fix hadn't worked?

**Check** (CloudCLI), after a minute for the report:

```run
scenario check install
```

<details>
<summary><b>Suggested CASE notes</b></summary>

```
INC-1001 - linux-vm
C - CAPTURE:  VEN install fails on linux-vm (Rocky Linux 9) with the VEN Pairing
              pairing script: "Illumio Package installation ...FAILED".
A - ASSIGN:   VEN case, installation. Customer OS configuration, not a product fault.
S - SUPPORT:  illumio_install.log: "requires libnfnetlink.so.0", "filtered out by
              exclude filtering". /etc/dnf/dnf.conf had exclude=libnfnetlink*.
              Removed it, installed libnfnetlink, re-paired: SUCCESSFULLY paired,
              Online. Support report generated. Profile checked: correct.
E - ESCALATE: No. Fixed. Ask the customer who added the exclude.
```

</details>

---

**6) Complete the build**

linux-vm is now paired. Repeat **L1 - PLAN Sprint**, steps 4 to 7: check the workloads, add the Roles, create the Deny policy, and move both workloads to Selective.

Then check your build in the **CloudCLI** tab. It must say **PASS** (if it fails on Selective or the policy, wait a minute for the policy to sync and run it again):

```run
check-baseline
```

> [!NOTE]
> To confirm compatibility and the libraries required for a VEN install, [click here](https://support.illumio.com/shared/software/os-support-package-dependencies/ven.html).

---

📗 L2 - Logs & Support Reports
==========

**1) Analyse a support report**

**a) Generate a new support report from the Console:** **Servers and Endpoints → Workloads → VENs** tab, click **linux-vm** in the **Name** column, then click **Generate Support Bundle**.

Watch it being created in the **Linux** tab (the command stops when the report has been sent):

```run
L=/opt/illumio_ven_data/log/report.log; tail -n 5 -f $L & for i in $(seq 100); do tail -n 3 $L | grep -qi 'successfully sent report' && break; sleep 3; done; sleep 1; kill $!
```

`ERROR:: RPM DB stat command does not exist` lines are normal on Rocky Linux 9 and can be ignored. Creation is complete when the log shows `Successfully created report`.

**b) Unpack it:**

```run
rm -rf /tmp/report; mkdir -p /tmp/report
tar -xzf /opt/illumio_ven_data/reports/illumio-agent-report.tgz -C /tmp/report
find /tmp/report -name 'agentmgr.log' -o -name 'platform.log'
```

**c) Find the WARNING and ERROR entries in agentmgr.log:**

```run
grep -hE 'WARN|ERROR' $(find /tmp/report -name agentmgr.log) | tail -10
```

**d) And in platform.log:**

```run
grep -hE 'WARN|ERROR' $(find /tmp/report -name platform.log) | tail -10
```

Note the **time** of each entry. This VEN is healthy, so these are background noise. In a real case, look for the entries that start when the problem started.

**Question:** which of these entries mark when the VEN was installed, and which repeat? Would you escalate any of them?

<details>
<summary><b>Answer</b></summary>

The entries from the minute the VEN was installed (`FIPS is not enabled`, and the missing firewall files and directory) happen once, at its first start. The `failed to open … ipt.rules.v6` error repeats every 10 to 20 minutes without anything changing. None of them need escalating: they are all normal startup or background entries from a healthy VEN.

</details>

---

📗 L2 - VEN Troubleshooting
==========

<details>
<summary><b>1) DNS issue (windows-vm)</b></summary>

**a) Test it while it works.** In the **Windows** tab:

```run
Test-NetConnection partner100.illum.io -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

You see `TcpTestSucceeded : True`. Note the **RemoteAddress**.

**b) Break it.** In the **CloudCLI** tab:

```run
scenario start dns
```

*Customer: "windows-vm stopped talking to the Illumio Console this morning."*

**c) Test again** in the **Windows** tab:

```run
Test-NetConnection partner100.illum.io -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

Now you see `RemoteAddress : 192.0.2.10` and `TcpTestSucceeded : False`. The PCE's name points to the **wrong address**.

**d) Find the cause.** Windows checks its **hosts** file before DNS:

```run
Get-Content C:\Windows\System32\drivers\etc\hosts | Select-String partner100
```

You see `192.0.2.10 partner100.illum.io`: someone added a line that sends the PCE's name to the wrong address.

**e) Fix it.** Remove the line, clear the DNS cache and restart the VEN:

```run
$h = "C:\Windows\System32\drivers\etc\hosts"
(Get-Content $h) | Where-Object { $_ -notmatch '192.0.2.10' } | Set-Content $h -Encoding ascii
Clear-DnsClientCache
& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' restart
```

**f) Test again:**

```run
Test-NetConnection partner100.illum.io -Port 443 | Format-List RemoteAddress,TcpTestSucceeded
```

You see the right address and `TcpTestSucceeded : True` again.

**g) Check** in the **CloudCLI** tab:

```run
scenario check dns
```

> [!IMPORTANT]
> **Remember:** wrong address = **DNS**. Right address but no connection = **network or firewall** (next issue).

</details>

<details>
<summary><b>2) Network issue (linux-vm)</b></summary>

**a) Test it while it works.** In the **Linux** tab:

```run
timeout 5 bash -c "</dev/tcp/partner100.illum.io/443" && echo "PORT 443 OPEN"
```

You see `PORT 443 OPEN`.

**b) Break it.** In the **CloudCLI** tab:

```run
scenario start routes
```

*Customer: "linux-vm stopped talking to the Illumio Console after last night's change window."*

**c) Test again** in the **Linux** tab:

```run
getent hosts partner100.illum.io
timeout 5 bash -c "</dev/tcp/partner100.illum.io/443" && echo "PORT 443 OPEN"
```

The name still gives the PCE's real addresses (so it isn't DNS), but the port test now fails with `connect: Invalid argument` instead of `PORT 443 OPEN`.

**d) Find the cause.** Look at linux-vm's routes:

```run
ip route | grep blackhole
```

You see **blackhole** routes: Linux throws away any traffic sent to these addresses. Compare them with the `getent` output in step c): those are the PCE's addresses. The extra one is the PCE's event service (`event-partner100.illum.io`), which the VEN also uses.

**e) Fix it.** Remove them and restart the VEN:

```run
ip route flush type blackhole
/opt/illumio_ven/illumio-ven-ctl restart
```

**f) Test again:**

```run
timeout 5 bash -c "</dev/tcp/partner100.illum.io/443" && echo "PORT 443 OPEN"
```

You see `PORT 443 OPEN` again.

**g) Check** in the **CloudCLI** tab:

```run
scenario check routes
```

</details>

<details>
<summary><b>3) Clock issue (linux-vm)</b></summary>

**a) Test it while it works.** In the **Linux** tab:

```run
curl -sS -o /dev/null https://partner100.illum.io && echo "CERTIFICATE OK"
```

You see `CERTIFICATE OK`.

**b) Break it.** In the **CloudCLI** tab:

```run
scenario start clock
```

*Customer: "linux-vm was restored from an old snapshot this morning and now the VEN can't connect."*

With the clock this far out, the **Linux** tab can stop responding, so work on linux-vm from **CloudCLI** for the rest of this issue:

```run
ssh linux-vm
```

**c) Test again** (in CloudCLI, the prompt now says `root@linux-vm`):

```run
curl -sS -o /dev/null https://partner100.illum.io && echo "CERTIFICATE OK"
```

Now you see `SSL certificate problem: certificate has expired`. But the PCE's certificate is fine...

**d) Find the cause.** Check linux-vm's clock:

```run
date
timedatectl
```

The date is **3 years in the future**, and `NTP service: inactive`: time sync is off. To linux-vm, the PCE's certificate looks expired.

**e) Fix it.** Turn time sync back on, wait until the clock is corrected (up to a minute), then restart the VEN:

```run
systemctl enable --now chronyd
timedatectl set-ntp true
chronyc waitsync 12
chronyc makestep
date
/opt/illumio_ven/illumio-ven-ctl restart
```

`date` now shows today's date.

**f) Test again:**

```run
curl -sS -o /dev/null https://partner100.illum.io && echo "CERTIFICATE OK"
```

You see `CERTIFICATE OK` again. Leave linux-vm:

```run
exit
```

**g) Check** in the **CloudCLI** tab (linux-vm is **Online** again within a minute or two):

```run
scenario check clock
```

> [!IMPORTANT]
> **Remember:** "certificate has expired" when the certificate is fine: **check the clock**.

</details>

<details>
<summary><b>4) VEN stopped (linux-vm)</b></summary>

**a) Test it while it works.** In the **Linux** tab:

```run
/opt/illumio_ven/illumio-ven-ctl status
systemctl is-enabled illumio-ven
```

Each VEN service (`venAgentMgr`, `venPlatformHandler`, `venVtapServer`, `venAgentMonitor`) says `is running`, and the last line says `enabled` (the VEN starts when the server starts).

**b) Break it.** In the **CloudCLI** tab:

```run
scenario start stopped
```

*Customer: "Policy changes aren't reaching linux-vm any more, and we think the VEN has stopped."*

**c) Test again** in the **Linux** tab:

```run
/opt/illumio_ven/illumio-ven-ctl status
systemctl is-enabled illumio-ven
```

Each VEN service now says `is not running`, and the last line says `disabled`: it won't start after a reboot either. `Agent state: selective` doesn't change: it is the workload's enforcement mode, not whether the VEN is running.

**d) Look in the Console.** linux-vm can stay **Online** for about 15 minutes, so don't wait for Offline. Go to **Troubleshoot → Events**: the VEN sent an `agent.goodbye` event when it stopped.

**e) Fix it.** Make it start at boot, then start it:

```run
systemctl enable illumio-ven
/opt/illumio_ven/illumio-ven-ctl start
```

**f) Test again:**

```run
/opt/illumio_ven/illumio-ven-ctl status
systemctl is-enabled illumio-ven
```

Every service says `is running` again, and the last line says `enabled`.

**g) Check** in the **CloudCLI** tab:

```run
scenario check stopped
```

> [!IMPORTANT]
> **Remember:** check the VEN is **running** and **enabled** before you test the network.

</details>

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

The `scenario` commands reach linux-vm and windows-vm from CloudCLI over **SSH**. To test SSH to both:

```run
vm-ssh-test
```

```run
scenario list
```

To undo a ticket: `scenario reset <name>`.
