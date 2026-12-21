---
slug: day1-onboarding
id: 3c5pymfuxwib
type: challenge
title: 'Day 1 - Onboarding: Workloads & VEN States'
teaser: VEN requirements, managed workloads, enforcement modes, connectivity and policy
  sync states, heartbeats
tabs:
- id: xaont7nb2jkb
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: tmpul5juq0nq
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: aggh83yh78h7
  title: win-01
  type: terminal
  hostname: win-01
- id: qnwgbxojyooa
  title: CloudCLI
  type: terminal
  hostname: cloud-client
  cmd: bash
difficulty: ""
timelimit: 0
enhanced_loading: null
---
📘 Onboarding: Workloads & VEN States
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

Finished? Click **Next**.
