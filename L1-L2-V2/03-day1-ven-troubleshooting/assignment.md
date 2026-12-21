---
slug: day1-ven-troubleshooting
id: xgsqymhgbnov
type: challenge
title: Day 1 - VEN Troubleshooting & Tampering
teaser: VEN command-line checks, support reports, tampering, then a failed install
  worked through CASE with a HAR file
tabs:
- id: b07d2wxjbrr0
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: jqf1mgsgx7cq
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: eflpllf1ymmy
  title: win-01
  type: terminal
  hostname: win-01
- id: woi2rjrfp6u9
  title: CloudCLI
  type: terminal
  hostname: cloud-client
  cmd: bash
difficulty: ""
timelimit: 0
enhanced_loading: null
---
📘 VEN Troubleshooting & Tampering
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

📘 Evidence collection: a failed install (CASE)
==========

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

📘 Evidence collection: Policy Check and a HAR file
==========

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

**Day 1 complete.** Save your notes. When your instructor says so, click **Next** until you reach **Close Lab**.

---

🛠️ Advanced
===

> [!WARNING]
> Only if your instructor asks. All in the **CloudCLI** tab.

```run
vm-ssh-test
```

```run
scenario list
```

To undo a ticket: `scenario reset <name>`.
