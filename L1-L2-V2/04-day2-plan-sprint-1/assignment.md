---
slug: day2-plan-sprint-1
id: l3vraepxn5o3
type: challenge
title: Day 2 - PLAN Sprint 1
teaser: Rebuild the PLAN baseline, troubleshoot an incorrect label, enforce Full
tabs:
- id: 8iywva6jw5ff
  title: Illumio
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: 02ketyqotpv7
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: gquqosnwzw3b
  title: win-01
  type: terminal
  hostname: win-01
- id: fappsj36umhi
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

**[Click here to open the Illumio Console]([[ Instruqt-Var key="MAGICURL" hostname="cloud-client" ]])**

If the link doesn't open, copy this into a new browser tab:

```
[[ Instruqt-Var key="MAGICURL" hostname="cloud-client" ]]
```

---

📗 PLAN Sprint 1
==========

**1) Rebuild the baseline**

Today's lab is new. Repeat **Day 1 - PLAN Sprint 1**, steps 1 to 4:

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

Finished? Click **Next**.
