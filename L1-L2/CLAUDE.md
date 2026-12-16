# L1-L2 - course memory

`! 26.x L1-L2` (slug `26x-l1-l2`): the Instruqt lab for **Illumio Support
Readiness for Partners**, L1 (Day 1, 4 h) and L2 (Day 2, 4 h), followed by a
written exam (not designed yet). Hands-on troubleshooting of the **VEN** and
the **unified (SaaS) Console** only. No on-prem PCE content.
Started 2026-12-09. Plan: `~/.claude/plans/new-project-is-called-cheerful-flamingo-*.md`.

## Rules (from Nathan)
- **OneDrive is READ-ONLY. IMPORTANT.** Never create, edit, move or rename anything under
  `~/Library/CloudStorage/OneDrive-Illumio/`. Read the decks and the Structure sheet there,
  and write any extracts to this folder or the scratchpad.
- **All L1-L2 material lives in this folder** (`CX-NEW/26x-course/L1-L2`), including
  this file. It is a subfolder of the 26x-course repo, at the same level as `Course Lab`
  and `Course Exam` (confirmed from Nathan's GitHub screenshot). There is no separate repo.
- Workflow, the same as for the 26.x Lab and the exams: edit here →
  `instruqt track push` → commit and push 26x-course (skip .DS_Store).
- "L1/L2" is fine in titles. Paths use `L1-L2`.
- **The class is delivered online** (Nathan, 2026-12-09): no "discuss with your neighbour" or pair work.
  Discussion prompts go to the instructor.
- The older `26x-lab-l1l2` repo / "! 26.x Lab COPY For L1/L2 Prep" track is a different,
  separately-owned thing. Don't touch it.

## Source of truth
The **"L1 L2" tab** of `26.x Structure.xlsx` (OneDrive `26.x/-appendix/`, read-only)
holds the blocks, timings and student outcomes. It is the only tab that applies.
Known differences from the sheet, decided by Nathan on 2026-12-09:
- 4 VMs and **no AWS**. The sheet's "LAB A" still says 1 Linux + 1 Windows + AWS.
- L1 "Evidence Collection" is a **lab** block here (the sheet says No Lab).
- A certificate fault is included. The sheet only lists certificates under Prerequisites.

## Build
A copy of `../Course Lab` (`! 26.x Lab`), with:
- **Kept:** magic link (`autoaccount`), service-account key + `pce-auth`, Crystal deployment,
  disable-all-rulesets, close-lab, Advanced section.
- **Removed:** AWS account, k3s host, the AWS/Containers/IR content and checks, the Crystal attack.
- **VMs:** `lnx-01`, `lnx-02` (Rocky 9), `win-01`, `win-02` (Windows Server). The names
  don't clash with `linux-vm`/`windows-vm`, and the Windows names are under 15 characters.
- **Host roles:** lnx-01 = Web and win-01 = DB (clean baseline). lnx-02 and win-02 are the
  break/fix targets. Baseline labels: App `support`, Env `Production`, Loc `lab`.
- **Traffic:** `setup-lnx-01` runs `app-check` (lnx-01 → win-01:22 every 30 s, logged to
  `/var/log/app-check.log`) and a web page on 8080. `setup-lnx-02` browses lnx-01:8080 and
  tries RDP to win-01 every minute. Crystal adds the datacenter noise.
- **Offline timer:** setup tries to set Disconnect & Quarantine to 300 s through the API
  (`l1l2-api offline-timer`). L1 Part 2 has the learner confirm it under
  Settings → Servers and Endpoints → Offline Timers. The default is 60 min for server VENs; the minimum is 300 s.

## Exercise design
L1 Part 1 decisions (Nathan, 2026-12-09):
- The Map check is the **last** step (5; label creation was folded into the pairing-profile step). Traffic takes ~16 min after pairing to be queryable
  (measured: first detected 17:02, in a query at 17:13, org 5704069; 2nd run org 5704073: paired 18:44, TCP 22 + RDP Reported Denied queryable 19:01 = +17.6 min. The clock runs from pairing, not Selective). Learners go on to L1 Part 2 if it's empty.
- Deny Rule source = IP list **Any**, not All Workloads ("keep it simple"). All Workloads only
  matches paired VENs, so the unpaired lnx-02's RDP would never show as Blocked in L1.
  It only affects RDP *into* Role db (win-01); lnx-02/win-02 are not otherwise affected.

**PLAN = Pair, Label, Analyse, eNforce** (Nathan, 2026-12-10; not spelled out in any deck). **CASE = Capture, Assign,
Support, Escalate.** Each is defined in the first line of the section that uses it.

**Renumbered 2026-12-15 (Nathan)** so ticket numbers follow the lab order: old T5→T1, T1→T2, T2→T3, T3→T4, T4→T5
(INC-200x the same; T6, T7 unchanged). All notes in this file use the NEW numbers; labs booted and git commits before
this date use the old ones.

L1 is guided (the learner breaks things and watches the effect). L2 is "mystery" tickets
started with `scenario start <name>` and worked through CASE.

| Name | Host | Fault | Used in |
|---|---|---|---|
| install | lnx-02 | `libnfnetlink` removed + `exclude=libnfnetlink*` in dnf.conf (VEN 25.2 on EL9 needs libnfnetlink.so.0, NOT ipset - it uses nftables; the pairing script uses `dnf localinstall`, so a plain removal gets re-fetched) | L1 Part 4 |
| T1 | lnx-01 | Console labels changed to DB / Development | L2 Part 1 |
| T2 | lnx-02 | blackhole routes for every PCE + event-PCE address (rebuilt 12-14, was a hosts-file DNS fault) | L2 Part 2 |
| T3 | win-02 | SYSTEM scheduled task turns the Ethernet adapter off for 10 min, then on; investigated in the Console only (rebuilt 12-14) | L2 Part 2 |
| T4 | lnx-02 | clock +3 years, chronyd off → certificate invalid | L2 Part 3 |
| T5 | lnx-02 | VEN stopped and disabled | L2 Part 3 |
| T6 | win-01 | Visibility Only, so the RDP Deny Rule is not enforced | L2 Part 4 |

The scenario code is embedded in `track_scripts/setup-cloud-client` (L1/L2 TOOLS block) and
written to `/usr/local/lib/l1l2/`. Transport: SSH from cloud-client to the VMs (Windows via
`powershell -EncodedCommand`, tried as the default user and then Administrator).
Console-side faults (T1, T6) go through the API (`l1l2-api`, sending hrefs only on PUT).

## Open - check on the first boot
1. Windows SSH, ROOT CAUSE (2026-12-09, 2nd boot): Instruqt puts CloudCLI's keys in
   `C:\ProgramData\ssh\administrators_authorized_keys` for the enabled admin user **`instruqt`**
   (Administrator is disabled on this image), but the file inherits `Authenticated Users:(RX)`,
   so Windows OpenSSH ignores it. Fix: `setup-win-01/02` run
   `icacls <file> /inheritance:r /grant Administrators:F /grant SYSTEM:F` at boot (log:
   `C:\l1l2-setup.log`), and `on_win` uses `instruqt@`. Still unproven at the time: that Instruqt runs
   setup scripts on Windows VMs. **CONFIRMED 2026-12-09 (3rd boot, org 5704069): `vm-ssh-test` passed on all
   4 VMs on a clean start, so Instruqt does run the Windows setup scripts.** The manual fallback is in Advanced.
2. VEN rpm dependencies: **DONE 2026-12-10** (org 5704087). `rpm -qR illumio-ven` (25.2.42, EL9) needs
   libnfnetlink.so.0 and nftables, not ipset. The install ticket (libnfnetlink removed + dnf exclude) was tested
   by hand: the pairing script FAILS -> `/var/log/illumio_install.log` names the library, the package and
   "filtered out by exclude filtering" -> remove the exclude, `dnf install libnfnetlink`, re-pair -> SUCCESS.
   `check install` = libnfnetlink installed -> no dnf exclude -> lnx-02 online -> support report file exists
   (`/opt/illumio_ven_data/reports/illumio-agent-report.tgz`, added 2026-12-10). Then INC-1001 in Support Pages
   (`/root/cases/install.json`) must have notes and status Resolved (`documented`, same as every L2 ticket, 12-10 EOD).
   Still to do: `scenario start/check install` end to end on a fresh lab (the scenario code is installed at boot).
3. Offline timer: **ROOT CAUSE FOUND 2026-12-10** (org 5704087). The Console still showed "Wait 1 hour" although
   the old PUT got 204. The setting is per VEN type: `workload_disconnected_timeout_seconds` =
   `[{scope:[], value:300, ven_type:"server"}, {scope:[], value:86400, ven_type:"endpoint"}]` (read back after Nathan
   set Custom 5 min by hand). `l1l2-api offline-timer` now sends both entries and READS BACK the server value.
   **Second cause, 2026-12-10 fresh lab (org 5704128):** all 12 boot tries (15:39-15:43) got **401 with both keys**;
   ~1 h later the same PUT gave 204 with either key. A new org refuses settings writes for its first minutes. Fix:
   background job `/usr/local/bin/set-offline-timer` (60 tries x 30 s, log `/var/log/offline-timer.log`), boot marker
   now `CHECK-OK: offline-timer-job-started`. Confirm on the next boot: the log says OK and the Console shows 5 min. Live proof: with DNS broken on win-02
   (heartbeats failing from 10:30), win-02 stayed Online under the 1 h default, and went **Offline** within ~1 min of
   saving 5 min (10:38).
4. Can the SA key create pairing profiles and change labels and modes? Nathan expects yes.
5. Windows VEN CLI path: **confirmed** from Admin Guide 26.1: `C:\Program Files\Illumio\illumio-ven-ctl.exe`
   (a `.ps1` sits next to it); logs are in `C:\ProgramData\Illumio\log`. Still to confirm in a
   live test: the Windows service names, and the stopped-VEN `status` wording that T5 greps for
   (`not running|stopped`; on Linux the running form is "venAgentMgr ... is running...").
6. RDP (3389) listening on win-01: **confirmed** 2026-12-09. Also confirmed: app-check OK lnx-01 → win-01:22,
   and ipset is installed on the Rocky image (whether the VEN needs it shows at L1 Part 4).
7. Clock skew on lnx-02 (T4): **CONFIRMED OK 2026-12-10** - the terminal kept working after +3 years.

## Support Pages tab (built 2026-12-10, Nathan's idea)
Service tab "Support Pages" on cloud-client:8090: `/usr/local/bin/support-pages` (python stdlib, embedded in
setup-cloud-client, started with nohup, `CHECK-OK: support-pages`). The ticket list is read from
`/usr/local/lib/l1l2/<name>.sh` (same as `scenario list`), ordered install, T1, T2, T3, T4, T5, T6. One free-text
notes box + status per ticket (Nathan chose a single box, not CASE boxes), saved to `/root/cases/<name>.json`.
"Check my fix" runs `scenario check`. "Download my cases" / "View all notes" export markdown. No instructor view:
each learner has their own lab. It replaced the `/root/case-template.md` copy workflow in the lab text (the
template file is still written at boot). Not tested live yet: the download from inside the Instruqt tab
iframe (View all notes is the fallback).

## Verified facts (live, 2026-12-10)
- Windows DNS break (win-02, hosts file -> 192.0.2.10): `Test-NetConnection` shows the wrong RemoteAddress;
  `status` stays Running/illuminated; agentmgr.log `ConnMgr: DIRECT connection failed` + `Failed to PUT
  .../heartbeat (internal error 28)`; platform.log `Timeout was reached ... 60001 milliseconds`, `Failed to GET
  .../policy?force=true (internal error 28)`. The same log lines appear for a 443 block (T3), so Test-NetConnection
  is what tells DNS from firewall. Unrelated noise: `map_security_principal_users (HTTP code 400)`.
- Windows DNS recovery (10:42): hosts line removed + Clear-DnsClientCache -> Test-NetConnection RemoteAddress
  162.159.142.39 (partner100), TcpTestSucceeded True -> `illumio-ven-ctl.exe restart` (stops the 4 services, starts
  the `ilowfp` driver + services) -> win-02 back **Online** in the Console within about a minute.
- Windows VEN stopped (win-02, `illumio-ven-ctl.exe stop`): each service "Stopping ...: Success"; `status` then shows
  every service **Stopped** but still **Enabled**, and STILL `Agent State: illuminated` (the state is the last known
  mode, not a health check). `Get-Service ven*` shows Stopped for venAgentMgrSvc, venAgentMonitorSvc,
  venPlatformHandlerSvc (display "Illumio VEN Platform Handler Service"), venVtapServerSvc. T5's check
  (`grep -qi 'not running\|stopped'`, Linux) would match this wording too.
- Windows VEN stop -> Console timing (org 5704087): last heartbeat 10:49:45, `stop` 10:50:50 -> Events
  `agent.goodbye` "Workload shutdown" (generated by win-02) -> Workloads still **Online** at 11:05 -> API
  `online=False agent=stopped` at 11:07:45 = Offline ~15-17 min after the goodbye = the **Decommission and IP
  Cleanup Timer** (15 min default; NOT changed by setup - Nathan: teach the real default). A silent loss (DNS) uses
  Disconnect and Quarantine instead. `illumio-ven-ctl restart` also sends agent.goodbye, then workload.online 3 s later.
- "VEN missed a few heartbeats" (system_task.agent_missed_heartbeats_check, Generated By System) is ONE event listing
  every VEN that missed heartbeats, incl. many Crystal simulated workloads (hrm-web03-prd, snsr-ctrl-01, ...).
- API poll for a workload's state: GET /workloads?hostname=X -> `online`, `agent.status.status`
  (stopped/active), `agent.status.last_heartbeat_on`. Long one-liners break when pasted into the Instruqt terminal
  (line wrap); give short lines or a heredoc script.
- **The Linux VEN removes nftables tables it didn't create** (lnx-02, 2026-12-10): a `lab443` table was gone in <20 s;
  `nft list tables` showed only the VEN's table, flipping between `ILO-FILTER` and `ILO-FILTER-X` (rebuild + swap).
  So L1 Part 5's Linux "Port 443" became a **Network block** with `ip route add blackhole` for every address of `<PCE>`
  and `event-<PCE>` (partner100: 162.159.142.39 + 172.66.2.35 Cloudflare; event-partner100: 20.46.225.85). Tested:
  TCP test -> `connect: Invalid argument` / BLOCKED, `connectivity-test` -> "Failed connectivity test with PCE";
  `ip route flush type blackhole` + restart fixes it; the terminal stays connected. The Console Offline time was not
  watched (expected ~5 min, as for DNS).
- `illumio-ven-ctl` is NOT on root's PATH on lnx-02 (the pairing-script install): use `/opt/illumio_ven/illumio-ven-ctl`.
- Clock fault (lnx-02, `systemctl stop chronyd; date -s "+3 years"`): the terminal STAYS usable (open item 7 closed);
  `openssl s_client ... | grep -i verify` -> `Verify return code: 10 (certificate has expired)` (0 (ok) before);
  `connectivity-test` -> "Failed connectivity test with PCE"; after a VEN restart platform.log shows
  `[tls] SSL_connect error: ... certificate verify failed`, `SSL handshake did not complete successfully; error =
  certificate has expired (10)`, `SSL certificate problem: certificate has expired`, with 2029 timestamps. Undo:
  `systemctl start chronyd; chronyc makestep` (200 OK, date back at once) + VEN restart.
- **The Windows VEN overrides Windows Firewall (win-02, 2026-12-14):** after `scenario start T3`, the rule
  `Corp Egress Policy 0421` (Outbound, Block, TCP 443) was Enabled, firewall ON in ActiveStore (Public profile,
  AllowLocalFirewallRules True), yet `Test-NetConnection` to the PCE AND www.microsoft.com:443 both succeeded, so win-02
  never went Offline. With `illumio-ven-ctl.exe stop` (which also unloads the `ilowfp` WFP driver; `start` prints
  "Starting ilowfp: Running"), microsoft.com:443 was BLOCKED at once. So **T3 as built does not break anything**; it
  needs a different fault. **Rebuilt 12-14:** T3 adds `New-NetRoute <ip>/32 -InterfaceIndex <loopback> -NextHop 0.0.0.0
  -PolicyStore ActiveStore` per address, no VEN restart (no goodbye), and verifies the break itself (prints NOT BROKEN). Check =
  no non-127/224/255 routes on loopback + Test-NetConnection 443 OK + online + documented.
  **Method CONFIRMED by hand 2026-12-14 (win-02):** New-NetRoute on ifIndex 1 accepted; with ONE of the PCE's two Cloudflare
  addresses routed, Test-NetConnection silently used the other (True) - every address must be routed. With both:
  `TCP connect ... failed`, InterfaceAlias `Loopback Pseudo-Interface 1`, SourceAddress 127.0.0.1 (now a walkthrough clue);
  tab stayed up. Routes in at 09:02:33 (+ event-partner100 20.46.225.85) -> win-02 **Offline** in the Console during the
  ~5-min watch (no goodbye -> Disconnect timer). Still untested: `scenario start/check T3` scripts on a fresh lab.
  WHY (Nathan's "VEN Firewall Coexistence" slide, 12-14): Windows Server default = **Exclusive** (no coexistence set) -> the VEN
  disables the Windows Firewall policy even in Visibility Only (disabled, not deleted; back on VEN stop / Idle / unpair).
  With Firewall Coexistence set for the scope, both enforce and a block by either wins. The same slide says Linux **nftables**
  "always effectively coexists" / "existing tables untouched" - which CONTRADICTS what we saw on lnx-02 12-10 (our `lab443`
  table gone in <20 s) and L1 Test 3's NOTE. Unresolved; check before teaching either claim.
- Ctrl+C in the Windows tab inserts `╚` characters; use Esc/Backspace.
- Windows VEN `illumio-ven-ctl.exe status` (win-02): services **venAgentMonitorSvc, venAgentMgrSvc,
  venPlatformHandlerSvc, venVtapServerSvc**, each shown "Running" and "Enabled", then `Agent State: illuminated`
  (= Visibility Only) and `Agent Type: server`.
- VEN support report (Linux, CLI): `gen-supportreport -y` runs in the background; log
  `/opt/illumio_ven_data/log/report.log`; file **`/opt/illumio_ven_data/reports/illumio-agent-report.tgz`**
  (overwritten each time) - NOT `/tmp` as Admin Guide 26.x p.353 says. It IS sent to the PCE
  ("successfully sent report agent-<org>-<agent>-<ts>").
- Policy reaches win-01 ~2 min after Selective (sync syncing -> applied). Reported Denied on the Map:
  +17 min (12-09) and +26 min (12-10) after pairing.

## Later
- Review the sources one at a time, asking first: 26501 L1.pptx → 26502 L2.pptx →
  working deck → CASE Partner Support Quickstart → `VC-VEN-CLI` repo.
- The written exam after both days.
- Whether to add `26x-l1-l2` to Course Lab Check's quick-check.

- **Full enforcement on lnx-01 (L2 Part 1, tested 2026-12-10, org 5704128):** the Instruqt terminal tab is served by
  `sandbox-agent` on **TCP 15778-15779**, NOT SSH. Under Full, an open tab survives (existing connection) until the
  next policy apply, then can't reconnect ("Please wait... trying to connect to the service"). An Any -> Web TCP 22
  rule did NOT bring it back (CloudCLI `ssh lnx-01` worked). Management rule = Any -> Web, TCP 15778-15779 only (Nathan 12-10: nothing in L2 SSHes to lnx-01; only vm-ssh-test, which fails for lnx-01 under Full - noted in Advanced).
  Nathan had found the same before via `ss -tnp`. Lesson: test, don't infer from one before/after.
  Ports not documented by Instruqt: setup-lnx-01 prints `CHECK-OK: sandbox-agent-ports` (or CHECK-FAIL with the new
  ports), and `26x-l1-l2` is now in CX-NEW/Verify Labs/tracks.txt (quick check not yet run on this track).
  **Then (Nathan 12-10): boot ruleset `Instruqt Lab Access - do not change`** (scope All, Any -> All Workloads,
  TCP 15778-15779; win-01/win-02 netstat confirmed same ports). `l1l2-api lab-access` creates + provisions just
  that ruleset (idempotent; 201 then 406 on org 5704128). Run as the LAST step of disable-all-rulesets (else that
  job would disable it); marker `CHECK-OK: lab-access-ruleset` is in /var/log/disable-all-rulesets.log (not the
  track log). The learner's management rule was removed from L2 Part 1 step 2 (a NOTE explains the real-world need).
- **Raw AUTOACCOUNT values in background processes (found 2026-12-10, org 5704128):** Support Pages' "Check my fix"
  failed ("workload lnx-01 not found") while `scenario check T1` passed in CloudCLI. The nohup'd page process had BOTH
  raw `["..."]` and clean copies of each AUTOACCOUNT_* var; its bash children (pce-auth) got the raw ones
  (`https://["partner100.illum.io:443"]/api/v2/orgs/[5704128]/...`). Fix: setup writes `/root/.l1l2-env` (root-only,
  clean values) and every tool loads it first (pce-auth, l1l2-api, common.sh/scenario, check-baseline, check-pce-api,
  check-api-keys, disable-all-rulesets). Check my fix also saves notes before it runs. T1's lab text now ends with
  Check my fix (no separate `scenario check T1` block); T1 check = Role Web + Env Production + notes not empty + Resolved.
- **All L2 tickets documented (2026-12-10 EOD, Nathan):** `documented <scenario> <INC>` in common.sh = Support Pages
  notes not empty + status Resolved; called last in T1-T6 checks (PASS line ends "...and INC-200x is documented").
  L2 Parts 2-4 text: each ticket ends with "Finish: in Support Pages ... Resolved ... Check my fix" (no `scenario check`
  run blocks). INC-1001 (`check install`) now the same (Nathan: "they should all be the same"): `documented install INC-1001`;
  L1 Part 4 ends with Check my fix (no `scenario check install` block).
- **L2 ticket format (Nathan 2026-12-11):** every L2 ticket (T1, T2, T3, T4, T5, T6) = customer quote, `scenario start`,
  **What you know**, **Your task**, 3 graded **Clues**, **Useful** commands, **Finish** (Support Pages + Check my fix),
  then a collapsed `<details>` "🔓 Walkthrough: step-by-step fix" with the full guided fix and a Remember box.
  CONFIRMED 2026-12-11 (Nathan screenshot): ```run blocks inside <details> render with copy + run buttons.
  CONFIRMED 2026-12-11: the systemd unit is `illumio-ven` (`systemctl is-enabled illumio-ven` -> enabled on lnx-01).
- **Tab lockout in Full after idle (2026-12-11):** sandbox-agent also holds an OUTBOUND conn (seen: 172.217.118.4:443, Google).
  Established flows survive Full; after idling it drops and can't reconnect (no outbound rule), tab dies though inbound 15778 is OPEN.
  Nathan REJECTED Any->443 outbound (too permissive). Chosen fix: lab text tells learners to set the workload to Selective until
  the tab returns, then back to Full. Possible later: FQDN-based IP list for the agent's hostname (unknown, untested).
- **Offline timer CONFIRMED 2026-12-11:** fresh lab set 300 s on attempt 1 (08:18) - the 12-10 boot 401s were most likely the raw
  `["..."]` AUTOACCOUNT values, fixed by /root/.l1l2-env. Retry job kept as a safety net.
- **T2/T3 restart the VEN on start (2026-12-11):** lnx-02 stayed Online after T2 - the running VEN keeps its open PCE connection,
  so /etc/hosts (T2) and a new outbound firewall block (T3) only bite on a NEW connection. scenario start now restarts the VEN.
  Same lab, no restart: lnx-02 DID go Offline on its own a bit later (VEN reconnected) - restart kept only to make timing predictable.
  REVISED same day: a restart is a clean stop -> agent.goodbye -> PCE may use the 15-min Decommission timer instead of 5 min.
  T2 now cuts the VEN's open 443 connections with `ss -K` (no goodbye) and only restarts if they survive (prints "started (VEN restarted)").
  T3 still restarts the Windows VEN - TIME IT on the next fresh lab; if ~15 min, drop the restart and say "allow up to 15 minutes".
  Both untested on a fresh lab.
- **PCE name is written into the lab text as `partner100.illum.io` (Nathan 2026-12-14)**, not `<PCE>` placeholders: learners
  copied `$P = "<PCE name>"` literally (PowerShell: "'<' operator is reserved" / "DNS name contains an invalid character").
  "Set the PCE name" steps are now `run` blocks; "Before you start" just states the PCE. If a lab ever lands on another
  PCE, search-replace `partner100.illum.io` in 01-lab/assignment.md. (Scripts still use AUTOACCOUNT_PCE_FQDN.)
- **on_win sets `$ProgressPreference = 'SilentlyContinue'` (12-14):** without it every Windows scenario printed a
  `#< CLIXML <Objs ...>` progress block ("Preparing modules for first use") after its output.
- **L2 Part 2 simplified (Nathan 2026-12-14):** "long-winded" PowerShell tickets confused learners. Now: INC-2002 = lnx-02
  blackhole routes (getent / nc / ip route / flush, ~6 short steps); INC-2003 = win-02 network outage, **Console only**
  (Events + Workloads, no commands). Learners start both, work INC-2002 first, then INC-2003 is a post-incident look.
  The loopback-route T3 (above) was replaced by this. **Adapter test CONFIRMED by hand 12-14 (org 5704215):** task started
  10:13:45, tab + SSH cut; `system_task.agent_offline_check` "VEN marked offline" (System; open it: hostname win-02,
  change `Online: No`) at 10:15:19 = only ~1.5 min after the cut (timer runs from the LAST HEARTBEAT); missed-heartbeats
  warning 10:15:50; NO agent.goodbye (an older one at 10:05:31 was from an earlier VEN restart - good timestamp lesson);
  adapter back 10:20:46, vm-ssh-test OK, tab reconnected by itself, win-02 Online by itself (no VEN restart).
  Back: **`workload.online`** "Workload came back online, after being offline", Generated By **win-02**, 10:25:23 = ~4.5 min
  after the adapter (VEN retry interval) -> start-to-Online ~15 min. Another missed-heartbeats warning at 10:21:09.
  INC-2003 = timeline table (offline / goodbye? / online / conclusion), works whether win-02 is still Offline or back.
  INC-2002's VEN restart gives an `agent.goodbye` from lnx-02 = deliberate distractor (check Generated By + time).
  Still untested: `scenario start/check T2` and `T3` as scripts on a fresh lab.
- **T4 cuts the VEN's PCE connections on start (12-14, org 5704215):** after `scenario start T4` the clock was +3 years and
  `openssl` gave `Verify return code: 10`, but platform.log showed NO certificate errors (last line: a successful
  handshake before the change): the VEN kept its open TLS connection (`venPlatformHand` -> event-<PCE> 20.46.225.85:443).
  `ss -K dst <ip> dport = 443` for each PCE/event address cut it (ss -K works on Rocky 9); within seconds:
  `2029-... ERROR:: [tls] SSL handshake did not complete successfully; error = certificate has expired (10)` and
  `SSL_connect error: ... certificate verify failed`. T4 start now does this (no VEN stop, so no goodbye).
- **Clock fault kills the lnx-02 tab (12-14):** with the clock +3 years the Instruqt agent's outbound TLS connection can't
  re-establish once it drops (seen: no 443 connections at all, tab dead; 12-10 it just hadn't dropped yet). `ssh lnx-02`
  from CloudCLI still works (no certificates). Fixing the clock brought the tab back by itself. INC-2004 now tells
  learners to work over `ssh lnx-02` from the start; walkthrough uses partner100.illum.io, no `$P`.
- **OPEN (Nathan 2026-12-14): Windows pairing in Idle?** Best practice is Idle for Windows workloads (Exclusive mode disables
  the Windows Firewall policy once the VEN leaves Idle). Support-DB is Visibility Only now. Before switching: test whether an
  Idle VEN reports flows (L1 Part 1 Map check needs Reported Denied RDP to win-01) and add an Idle -> Visibility step in L1
  Part 1. T3 (adapter outage), L1 Tests 1-2 and T6 don't depend on it. Do it in the same content pass as the L1/L2 repeats review.
- **T7 / INC-2007, L2 Part 5 layered case (built + hand-tested 2026-12-14, org 5704215, hot-installed T7.sh on a running lab):**
  `scenario start T7` = `illumio-ven-ctl unpair saved` (removes the rpm AND /opt/illumio_ven; PCE deletes the workload;
  Events `agent.deactivate` "VEN unpaired", Generated By lnx-02) -> `dnf remove bind-utils` (illumio-ven 25.2 EL9 requires it
  by package name; only the VEN requires it; from @appstream) + sed-range disables `[appstream]` in /etc/yum.repos.d/rocky.repo
  -> blackhole routes. Seen, in order: pairing script `curl: (7) Couldn't connect to server` -> flush -> `Illumio Package
  installation ...FAILED`, log `nothing provides bind-utils needed by illumio-ven-... from @commandline` / `Failed dependencies`
  -> `dnf install bind-utils` = `No match for argument` -> `dnf repolist --all` appstream disabled -> `dnf config-manager
  --set-enabled appstream` (dnf-plugins-core is installed) -> install OK -> pairing script `VEN has been SUCCESSFULLY paired`
  -> `agent.activate` "VEN paired". Deeper dive on L1 Part 4 (dnf exclude) and repeats the blackhole as one layer.
  Still untested: `scenario start/check T7` and Support Pages INC-2007 on a fresh lab.
- **Fixed-but-undocumented result (Nathan 2026-12-14):** `documented` no longer prints FAIL (read as "my fix didn't work").
  It prints `FIXED - the workload is working again. To close INC-x: ...` and exits 3; Support Pages shows it in an **amber**
  box (class ALMOST, matched on `FIXED - `). Green PASS still needs notes + Resolved. Applies to every ticket.
- **Spreadsheet outcome gaps closed (2026-12-14, Nathan "sure"):** INC-2006 adds **Troubleshoot → Policy Check** (CONFIRMED live 16:54
  during T6: fields Source / Destination / Destination Port and Protocol + a 'Corporate' dropdown + Check; banner 'Result:
  Connection is blocked by deny rules'; Match Rules: Override Deny 0 / Allow 0 / Deny 1, lists the Support-Lab-Policy rule) + a HAR how-to (DevTools → Network → Preserve log →
  Save all as HAR); INC-2002 adds `illumio-ven-ctl connectivity-test` before/after; L2 Part 3 intro adds `grep -E "ERROR|WARN"`
  on both logs + `tar -tzf` of the support report + **Troubleshoot → VEN Support Bundles** (CONFIRMED live 16:44: CLI report listed, Generated By
  "Unknown", Download button; a pre-unpair report stays as "lnx-02 (Unpaired)"; unpair empties /opt/illumio_ven_data/reports/); INC-2007 requires a support report (T7 start deletes the old one; check tests the file); L1 Part 4 mentions HAR.
  Still open vs the sheet: L2 Part 4 "investigate policy-sync issues" (needs a new fault) and a Day 2 DNS fault (must be a
  deeper dive than L1 Test 1). "How this lab works" rewritten: tabs, run/copy blocks, `<name>`, case-sensitive names, SSH from
  CloudCLI when a tab dies, VEN CLI for Linux and Windows on separate lines.
- **connectivity-test (lnx-02, 2026-12-14):** plain form prints NOTHING on success (exit 0); `-v` prints PCE, IPs returned,
  `partner100.illum.io 204 pass`, `Last Successful HB`. Lab uses `-v` for evidence. Healthy-VEN log noise seen: platform.log
  `'get_current_files_hash_impl' failed to open .../ipt.rules.v6` ~every 10 min, agentmgr.log `FIPS is not enabled`,
  `[file_based_cache] Can't get mod time` at pairing. Part 3 intro now warns about it.
- **Support report contents (lnx-02, 2026-12-14):** `agent-<org>-<agent id>-<YYYYMMDDhhmmss>/` with top-level folders
  agentmon, backup, config, containers, dumps, firewall, ipsec, log, system. system/ has route, resolv.conf, os-release,
  hostname, netstat, illumio.conf, ip, sysctl, SELinux/... (88 KB, owner ilo-ven).
  `tar -xzOf <report> --wildcards '*/system/route'` CONFIRMED: prints `ip route` format (default via 10.192.0.1 ...).
- **INC-2006 Traffic CONFIRMED (16:58, during T6):** Explore → Traffic, Dest win-01, 3389 TCP. Reported View: lnx-02 -> win-01
  Reported **Denied** (Last Detected 16:39, before T6). **Draft View** (dropdown top right): Draft **Unenforced Deny** + Reported
  Denied side by side. Also a 'Deleted Workload IP' row (old lnx-02 before T7's unpair), Draft 'Rules not calculated', Reported
  Unknown. HAR: Nathan uses Firefox (Persist Logs, 'Save All As HAR'); text now covers Chrome and Firefox.
  Firefox HAR CONFIRMED (17:00): Network toolbar cog ⚙ menu = Persist Logs (ticked for Nathan), Import HAR File, Save All as HAR.
  HAR import showed nothing until 'All' was clicked (HTML+XHR filters were on, sticky); import on about:blank, not about:newtab.
- **T5 stop -> start inside the 15-min timer (lnx-02, 2026-12-14 17:58-18:02):** `agent.goodbye` 17:58:16 from lnx-02, VEN
  started ~2 min later, NO `workload.online` (PCE never marked it offline). INC-2005 step e now uses `connectivity-test -v`
  (Last Successful HB after the goodbye) as the evidence instead. (`workload.online` only follows a real Offline, or a restart.)
- **Windows VEN CLI CONFIRMED (win-01, 18:04):** `& 'C:\Program Files\Illumio\illumio-ven-ctl.exe' status` works in the tab
  (prompt `[WIN-01]: PS C:\>`); Selective shows `Agent State: selective`. `connectivity-test -v` on
  Windows lists per IP: `[0] 162.159.142.39 204 pass`, `[1] 172.66.2.35 204 pass`, then Last Successful HB (Linux: one line
  per host name).
- **Idle reports no traffic (Nathan, 2026-12-14):** confirmed from his product knowledge, so the Idle-traffic live test is not
  needed. L1 Part 1's "set win-01 to Visibility Only now, an Idle VEN reports no traffic" stands. Still to see on a fresh lab:
  how long the Map takes when win-01 goes Idle -> Visibility Only right after pairing.
- **4 VMs kept (Nathan, 2026-12-14):** 2 VMs can't work (no unpaired source for the L1 Map IP List lesson, no unpaired Linux
  for INC-1001, faults would break the clean baseline). If cost/boot time ever matters, the realistic cut is 3 VMs without
  win-02 (L1 Tests 1-2 + T3 onto win-01, after T6). Revisit only after the full end-to-end retest.
- **Outcomes re-check (2026-12-14, Nathan "yes"):** added (text only) a **case type -> evidence table** (UI / VEN / Policy / Other;
  UI row has HAR + browser and version) in L1 Part 4 step 4, referenced from L2 Part 5; INC-1001 step 5 adds screenshots + a
  **pairing profile check** (labels, enforcement, key uses/lifespan); L2 Part 4 opens with a policy-concepts discussion (rule order
  Override Deny > Allow > Deny, application vs organizational policy, scope, intra- vs extra-scope) with suggested answers.
  TO VERIFY in the UI on the fresh lab: whether the Console labels policies 'application'/'organizational' and shows intra/extra-scope
  rules separately - adjust the wording to match. Still open vs the sheet: L1 Console/policy CASE exercise (could reuse the PLAN
  sprint's deny rule + Selective as the 'recent change'), L1 Part 2 'VEN deployment requirements', L2 Part 4 policy-sync fault.
- **Agent state wording (Nathan, 2026-12-14):** `status` uses the Console's mode names (idle / selective / full) on Linux and
  Windows; the ONLY difference is Visibility Only = `illuminated`. The old lab text ("enforced in Selective or Full") was wrong and
  was never seen in real output. L2 Part 1 now says lnx-01 in Full shows `full`.
- **L1 Part 5 Test 3 (network block) REMOVED (Nathan, 2026-12-15):** it felt like a second DNS test and was the same blackhole fault as
  INC-2002 on the same host. Its one-line lesson (wrong address = DNS; right address, no connection = network/firewall) moved into Test 1's
  Remember box. L1 Part 5 is now Test 1 DNS, Test 2 stopped VEN, Test 3 wrong clock (was Test 4); older notes above use the old numbers.
  The unresolved "VEN removes tables it didn't create" note went with it. Wrong clock still overlaps INC-2004 (left in for now).
- **Test 2 timing re-confirmed (2026-12-15):** goodbye 08:59:41, still Online at 09:11, then Offline with an offline event; Online again
  soon after `start`. The 15-minute wait is now optional in the text, in its own callout.
- **Pre-Day-2 script fixes (2026-12-15):** Support Pages' "Download my cases" opened a blank page with no file from the Instruqt tab, so
  it and "View all notes" were replaced by **Copy all my cases** (same page, clipboard; endpoint `/api/export`). `check-baseline` now also
  checks the Deny Rule is enabled, covers TCP 3389 and points to Role db (unreadable services are accepted). `scenario start T6` refuses
  unless win-01 is in Selective/Full. Tested locally with mock data only; confirm all three on the next fresh lab.
- **Confirmed live 2026-12-15:** INC-1001 Check my fix goes green; offline timer 300 s on attempt 1; with Support-DB pairing in Idle then
  Visibility Only, the Map shows RDP 3389 to win-01 as Reported Denied.
- **Console path (Nathan, 2026-12-15; matches System PCE/capture/menu-raw.json):** Events, VEN Support Bundles and Policy Check are under
  **Settings → Troubleshoot → ...**, not a top-level Troubleshoot menu. Lab text corrected everywhere. Check menu paths against that file.
- **T2 + T3 scripted on a fresh lab (2026-12-15, Events screenshot):** offline_check 16:00:23 and 16:03:33 (one per ticket; the second is
  after lnx-02 was back, so win-02's), lnx-02 goodbye 16:01:12 + online 16:01:14, win-02 `workload.online` 16:10:29, no win-02 goodbye.
  So learners see TWO offline events: INC-2003 step a now says so. Events page has Run and Refresh buttons (top right).
- **Support report retention CONFIRMED (lnx-02, 2026-12-15, org 5704239):** two CLI reports from the same VEN -> one local file (report.log:
  `Saving report illumio-agent-report-<ts>.tgz to illumio-agent-report.tgz`, so the second overwrites the first) but TWO rows in VEN Support
  Bundles. No limit on how many the PCE keeps was tested. Added to the L2 Part 3 warm-up.
- **T4 scripted on a fresh lab CONFIRMED (2026-12-15, org 5704239):** date 2029, `certificate has expired (10)` in platform.log within a
  couple of minutes, VEN retries ~every 40 s, the lnx-02 tab stayed up. A VEN restart does NOT speed up Offline (the PCE timer decides).
- **L1 Part 5 wrong clock test REMOVED (Nathan, 2026-12-15):** same host, fault and fix as INC-2004. L1 Part 5 is now two tests, both on
  win-02: Test 1 DNS failure, Test 2 stopped VEN (INC-2005 is the deeper Linux version: also disabled at boot).
- **Support Pages result bars (2026-12-15, Nathan: the pale green PASS wasn't obvious):** solid green `✅ PASS - ticket closed`, amber
  `⚠️ FIXED - not closed yet`, red `✖ FAIL - not fixed yet`. A ✅ by the ticket number = Check my fix really passed (`passed` in the case
  json, set by the server only; cleared by a non-Resolved status or a failed re-check). The Resolved badge only shows the status picked.
- **T5 scripted on a fresh lab CONFIRMED (2026-12-15):** Check my fix PASS. INC-2001 to 2005 all done on org 5704239; T6 and T7 to go.
- **T6 scripted on a fresh lab (2026-12-15, org 5704239):** `scenario start T6` saved `selective` and win-01 went to Visibility Only; RDP OPEN
  from lnx-02 at 19:34. Traffic lagged: the 19:30:13 query showed win-01 as Selective Enforcement, Denied in both columns; a new Run at 19:35
  (Timestamp 19:35:40, Last Detected 19:30:23, screenshots) showed win-01 as Visibility Only and Unenforced Deny in BOTH columns. Nathan
  saw it change in stages over a few refreshes, a few minutes apart (Reported first, Draft later, by his account; on 12-14 Draft was first), so
  the order is NOT fixed and step d doesn't promise one. Switching Draft/Reported View does not re-run the query (same Timestamp). INC-2006 now has an RDP BLOCKED check
  before `scenario start`. Removed the 'Deleted Workload IP' note: it only appeared because T7 had run first. Check my fix for T6 not confirmed yet.
- **T6 second run, timed (2026-12-15, org 5704239):** `scenario reset T6` -> Selective, RDP BLOCKED. Start 19:43:02 -> still BLOCKED 19:43:34 -> RDP
  OPEN 19:43:44 (~42 s). win-01 Online, Policy Sync Active, Visibility Only. Traffic: Last Detected stuck at 19:41:50 (Denied) in queries up to
  19:54, then at 19:58:25 Last Detected 19:53:57 and Unenforced Deny in BOTH columns = ~12-15 min after the start. Traffic arrives in batches: two
  queries 26 s apart gave Last Detected 19:34 and 19:41, so different results in Reported and Draft View can simply be different queries.
  Step d now says check **Last Detected** (not Timestamp = when Run was clicked) and "about 15 minutes". Reset does not clear Support Pages notes.
- **INC-2006 Traffic is OPTIONAL (Nathan, 2026-12-15: learners can't wait 15 minutes):** walkthrough is now c workload (Online + Policy Sync Active +
  Visibility Only), d Policy Check, e Traffic (OPTIONAL, "don't wait"). Core evidence = RDP test + mode + Policy Check.
- **T6 fix + Policy Check CONFIRMED (2026-12-15):** Policy Check screenshot matches step d exactly. After win-01 went back to Selective, RDP stayed OPEN
  for 12+ tests and was BLOCKED by 20:05:12 (save time not noted, under ~4 min). Step g now tells learners to wait and retry. Check my fix
  does not test RDP, only the mode + notes + Resolved.
- **HAR exercise (2026-12-15, Firefox 162):** Nathan's HAR had 529 requests (447 data.eu.pendo.io with status 0), not "about 15". Filtering the Network tab by
  `policy_check` (Nathan's idea, screenshot) leaves 6 rows: 4 GET (draft + active, each twice, reason unknown) + 2 OPTIONS, all 200. Healthy Console
  noise: gw.console.illum.io `/integrations/api/v1/noop` returns 401. Learners save first, then filter. Chrome not tested.
- **T6 / INC-2006 fully CONFIRMED (2026-12-15):** Check my fix green on org 5704239. Only T7 and Copy all my cases are left to test there.
- **Copy all my cases CONFIRMED (2026-12-15):** works from inside the Instruqt tab on org 5704239.
- **HAR exercise in Chrome CONFIRMED (2026-12-15, screenshots):** checkbox is **Keep log** (not Preserve log); down arrow opens the Save window directly
  (`console.illum.io.har`, no sanitized choice shown); filter `policy_check` = 2 `preflight` + 4 `fetch`, all 200; no Method column by default. Chrome's cog
  only opens settings, and Nathan followed the Firefox column by mistake, so the exercise is now steps a-e with a line per browser. The
  'open a HAR later' row was removed. DevTools records only the tab it was opened in (Nathan first had it on another tab).
- **T7 / INC-2007 CONFIRMED on a fresh lab (2026-12-15, org 5704239, Nathan: "all worked"):** `scenario start T7`, the three fixes, re-pairing, support report and Check my fix. Done as a quick run with the fix commands given (12 minutes of lab left), so the T7 clues and walkthrough text were not followed step by step. All tickets T1-T7 + INC-1001 are now confirmed scripted.
- **Policy wording CONFIRMED in the Console (2026-12-15, screenshots):** Segmentation -> Policies has tabs All Policies / **Organization Policies** /
  **Application Policies** / Rule Search. Inside a policy, the **Scope Type** column shows **Intra-Scope** for both Allow Rules AND the Deny Rule from IP list
  Any; the old L2 Part 4 answer called that rule extra-scope (wrong, fixed). `Instruqt Lab Access` (scope All) is under Organization Policies
  and `Support-Lab-Policy` under Application Policies (screenshots). Extra-Scope definition
  CONFIRMED by Nathan: the scope of the policy only applies to the destination.
- **`check-baseline l2` CONFIRMED (2026-12-15):** PASS at the end of Day 2, with lnx-01 in Full and win-01 in Selective.
- **VEN Support Bundles after T7 CONFIRMED (2026-12-15, screenshot):** new `lnx-02` report 20:58 plus three `lnx-02 (Unpaired)` reports from earlier, all downloadable.
- **Fit-and-finish pass (2026-12-15 evening):** read the whole lab against the scripts. Fixed: Close Lab still said 'Download my cases'; menu names now match the
  Console (`Servers & Endpoints`, `Segmentation → All Policies`, `Label Management → Labels`); 'Last Applied Policy' everywhere; Parts 1-2 no longer claim the
  tickets break the PCE name; INC-2001 Traffic marked optional (15 min); INC-2007 walkthrough cause numbers match its summary table; T6 NEEDS text; README.
  Script change (T6 NEEDS) needs a new lab boot to show. INC-2007's claim that a Console unpair shows a user as
  Generated By was REMOVED (never seen live). To check at the end of the next lab: unpair win-02 in the Console, compare its events with T7's agent.deactivate.
- **Day 1 full run by Claude in Chrome (2026-12-16, org 5704282): all five parts work.** Timings: RDP BLOCKED ~2 min after Selective; DNS break -> Offline in
  78 s (timer runs from the last heartbeat); stopped VEN goodbye 09:57:11 -> offline_check 10:15:15 (18 min); Traffic complete 24 min after pairing.
  Text fixed (Nathan approved): Add Rule opens on Override Deny Rule, service `rdp` not `S-RDP`, Confirm & Provision, Map opens empty (Destination + Run +
  double-click), log errors can take ~5 min, 15-20 min. Pairing-profile field names and label creation: Nathan said don't bother. Dependency page: use its
  default version (26.2.21 lists libnfnetlink and bind-utils for Rocky 9).
- **Simulated policies are now really off (2026-12-16, Nathan approved).** `disable-all-rulesets` used to change only the DRAFT, so 15 Crystal policies stayed
  live and Pending: in INC-2001 Policy Check said "blocked by override deny rules" (`3. Dev Prod Separation`) instead of no rule, and Drafts & Versions was
  never empty. The job now also provisions exactly those policies (never `Support-Lab-Policy` or `Instruqt Lab Access`); marker `CHECK-OK: simulated-policies-off` in
  /var/log/disable-all-rulesets.log. Same API request tested by hand on org 5704282: 15 -> 0 live. The setup job itself is NOT yet seen on a fresh boot.
- **Console Enforcement menus hide `Full` until you scroll** (workload Edit and pairing profile, seen 2026-12-16). Pairing profiles DO offer Full.
- **`status` in Full says `Agent state: enforced`** (lnx-01, seen 2026-12-16), NOT `full` as noted on 12-14. Selective = `selective`, Visibility Only = `illuminated`.
- **INC-2001 timed (2026-12-16):** start 10:49:41 -> first FAIL 10:50:59; labels fixed ~10:52 -> OK 10:53:14. Check my fix passes before the app recovers.
- Rule service field: typing a port finds nothing until **Port/Port Range** is chosen in the menu.
- **Day 2 full run by Claude in Chrome (2026-12-16, org 5704282): INC-2001 to INC-2007 all PASS**, INC-2007 worked from the lab text (walkthrough followed step by step).
  Timings: T2+T3 started 10:59:06-16 -> offline events 11:02:08 and 11:05:15 (win-02), win-02 `workload.online` 11:09:48, no goodbye; T4 needed the second
  `chronyc makestep`; T6 start 11:30:25 -> RDP OPEN 11:31:05, BLOCKED again 11:35:21; T7 start takes ~21 s. The HAR exercise was not repeated (confirmed 12-15).
  Run on the Day 1 lab, not a fresh Day 2 lab. Part 3's warm-up calls lnx-02 healthy, but agentmgr.log still shows INC-2002's connection errors.
- **Console unpair vs server unpair, SEEN LIVE (2026-12-16, org 5704282):** unpairing win-02 from the Console gives TWO events: `agents.unpair` "VENs unpaired", Generated By
  the **user** (12:08:29), then `agent.deactivate` "VEN unpaired", Generated By **win-02** (12:09:28). An unpair on the server (T7, lnx-02) gave only
  `agent.deactivate` from the workload. So the presence of `agents.unpair` is what shows it was done in the Console, not who generated `agent.deactivate`.
- **Progress report at shutdown (2026-12-16, Nathan, for peer review of this lab only).** `lab-progress` (on cloud-client, written by setup) prints `PROGRESS:` lines:
  both baseline checks, each ticket (started / checked / passed / status / length of notes, never the notes), the four VMs and a total. Both cleanup scripts run it
  with `--once` before the Crystal teardown, so it lands in the Instruqt track log. `scenario start/check` and `check-baseline` log to `/root/.l1l2-state/history`.
  Read it on the Mac with `./progress-report.sh [72h] [session id]`. Instruqt logs go back at least 7 days (real limit unknown). Tested locally only;
  NOT yet seen on a real shutdown.
