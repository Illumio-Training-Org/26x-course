---
slug: day1-plan-sprint-1
id: nnlehw0w7rbh
type: challenge
title: Day 1 - PLAN Sprint 1
teaser: Pair, label, analyse and enforce a deny policy on lnx-01 and win-01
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
> **Day 2?** Day 2 starts on a new lab. Click **Next** at the bottom of each Day 1 lab until you reach **Day 2 - PLAN Sprint 1**.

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

📘 PLAN Sprint 1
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
> Traffic takes **15-30 minutes** after pairing to appear. If the Map is empty, carry on with the next lab and come back.

**Explore → Map**:

1. Set **Destination** to Application `support`, then click **Run**.
2. Double-click **lab → Production → support** until you reach **Web** and **db**.
3. Click the **Web → db** line and open its **Traffic** tab:

- **TCP 22**: lnx-01's app checking its database every 30 s. Allowed.
- **TCP 3389**: lnx-01 trying RDP every minute. **Denied** by your Deny Rule.

Compare the **Draft** and **Reported** Policy Decision columns, and click **Run** again after a few minutes.

---

Finished? Click **Next**.
