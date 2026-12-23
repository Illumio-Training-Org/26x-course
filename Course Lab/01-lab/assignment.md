---
slug: lab
id: 0iwyndff1yrm
type: challenge
title: Illumio Lab Environment
teaser: Access the Illumio Console, then pair workloads, onboard AWS, and connect
  a container cluster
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
      <h1>Welcome to your Illumio Training Lab</h1>
      <p>This is your opportunity to:</p>
      <ul>
        <li>Learn how Zero Trust Segmentation protects against breaches</li>
        <li>Discover how Illumio seamlessly integrates with cloud platforms</li>
        <li>Gain actionable strategies to enhance your security posture</li>
        <li>Connect with industry experts and peers in your field</li>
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
- id: bsyqdarauo6o
  title: Illumio & AWS
  type: service
  hostname: cloud-client
  path: /
  port: 80
- id: 0rhfq6etjyj0
  title: Linux
  type: terminal
  hostname: linux-vm
  cmd: bash
- id: zypajvn3m49u
  title: Windows
  type: terminal
  hostname: windows-vm
- id: vx2su45qlgam
  title: CloudCLI
  type: terminal
  hostname: cloud-client
  cmd: bash
- id: 95rvgmf301by
  title: k3s console
  type: terminal
  hostname: host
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


🧩 Workloads
==========

Onboard the Linux and Windows VM.

**1) Create a Pairing Profile**

**Servers and Endpoints → Pairing Profiles → Add**:

- Name: `VEN-Pairing`
- Enforcement: Idle
- Node Type: Server VEN
- Initial VEN Version: Current Default
- Labels: `Web`, `pos`, `Production`, `lax`
- Uses Per Key: Unlimited Uses
- Key Lifespan: 6 Hours

**Save → Generate Key**

---

**2) Pair the Windows Workload**

Copy the Windows Pairing Script from the profile. Run it in the **Windows** tab. Verify the VEN pairs in Idle mode with the profile labels applied.

---

**3) Pair the Linux Workload**

Copy the Linux Pairing Script from the profile. Run it in the **Linux** tab. Verify the VEN pairs in Idle mode with the profile labels applied.

---

**4) Verify Connectivity**

**Servers and Endpoints → Workloads**. Filter Name contains `vm`. Click each workload and review its Summary, Processes, Rules, Denied Traffic, and Ransomware Protection tabs.

---

**5) Explore VEN Command Line**

In the **Linux** tab:

```run
cd /opt/illumio_ven/
```
```run
./illumio-ven-ctl help
```
```run
./illumio-ven-ctl version
```
```run
./illumio-ven-ctl status -v
```
```run
./illumio-ven-ctl check-env
```
```run
./illumio-ven-ctl restart
```
Try a few of the commands shown above using the **run** option.

---

**6) Change Enforcement**

**Servers and Endpoints → Workloads**, select **linux-vm**, click **Enforcement → Enforced (Full)**. Return to the **Linux** tab and try interacting with it — access is blocked (no matching rule, expected). Change enforcement back to **Selective**, wait a few minutes, then confirm access is restored.

---

**Check your work** (run in the **CloudCLI** tab):

```
check-workloads
```

> [!NOTE]
> **Optional — Unpair a VEN from the Console** (only if you need to, for example to pair a workload again from scratch)
>
> 1. Go to **Servers and Endpoints → Workloads**, then select the **VENs** tab.
> 2. Tick the workload (**linux-vm** or **windows-vm**).
> 3. Click **Unpair**.
> 4. Choose what happens to the workload's firewall. Revert it to its state before Illumio was installed, or open all ports.
> 5. Confirm. The VEN uninstalls itself from the workload and the workload drops out of the list.
>
> To pair it again, repeat **2) Pair the Windows Workload** or **3) Pair the Linux Workload** above. Until you do, **check-workloads** will report the workload as not paired.

---

**Lab Complete**

🧩 Cloud
==========

Onboard the AWS account to Illumio and map cloud tags to labels.

**1) Login to AWS**

Login using the AWS credentials in the **Illumio & AWS** tab.

> [!IMPORTANT]
> You **must** switch the region to **N. Virginia (us-east-1)** before continuing — you will not see the right resources in any other region.

Search **EC2** and verify running instances are present.

---

**2) Onboard AWS**

In the Illumio Console: **Cloud → Onboarding → Add AWS → Select Account**. Configure:

- Name: `AWSOnboarding`
- Account ID: from the top right of the AWS Console (12 characters)

Ensure **Read Write Access** is **YES → Continue**. Under Service Account, **Add a New Service Account** named `OnboardingAccount` → **Create**. Download the credentials, **Close**.

> [!IMPORTANT]
> Do NOT press Continue until the next step is completed.

Type of Integration: **Create IAM Roles on AWS**.

- The AWS Console opens at Create Stack (region **us-east-1**)
- Scroll to **IllumioServiceAccountSecret**, paste the `ServiceAccountToken` from the downloaded credentials
- Agree to the terms → **Create Stack**
- Wait for **Illumio Integration – CREATE COMPLETE** (refresh if needed)
- Back in the Illumio Console: **Continue → Confirm and Finish**
- Verify the account appears

---

> [!IMPORTANT]
> Onboarding may take **10–15 minutes** to complete before continuing with the rest of the instructions.

---

**Check your work** (run in the **CloudCLI** tab):

```
check-cloud
```

---

**3) Security Review**

**Cloud → Security Review → Review**. Select the account → **Approve Security Review → Approve**. Back at **Cloud → Onboarding**, enforcement now shows **Yes** (refresh if needed).

---

**4) Tag to Label Mapping**

**Label Management → Labelling Method → Tag to Label Mapping → Add Mapping**. Ensure **AWS** is selected, filter by the AWS account.

- Cloud Tag Key **Role** → Add to selection → Maps to Illumio Label Type **Role** → **Confirm & Add**
- Cloud Tag Key **location** → Add to selection → Maps to Illumio Label Type **Location** → **Confirm & Add**

---

**5) Application Mapping**

**Cloud → Application Discovery → Application Definitions → Discovery Rules → Add**:

- Rule Name: `AppDiscovery`
- Rule Type: Cloud Tags
- Cloud Tag Keys: `app`

Auto-Approve **ON → Save → Confirm and Save**.

---

**6) Deployment Definitions**

**Cloud → Application Discovery → Deployments → Add First Deployment**.

In the AWS Console, search **Subnets** and note the Subnet IDs for the Production and Development subnets.

Production:
- Environment: `Production`
- **Add → Add Regions** → `us-east-1` → Add
- **Add → Add Virtual Networks** → select the VPC → Add
- **Add → Add Subnets** → select the Production subnet → Add
- **Save**

Development:
- Environment: `Development`
- **Add → Add Regions** → `us-east-1` → Add
- **Add → Add Virtual Networks** → select the VPC → Add
- **Add → Add Subnets** → select the Development subnet → Add
- **Save**

> [!IMPORTANT]
> Ensure both deployments — Production and Development — are added before continuing.

---

**7) Enable Flow Logs**

- AWS steps:

1. Search AWS for S3 and locate the S3 bucket that has been created already.
2. View the properties of the bucket and copy the ARN.
3. Go to the VPC console at https://console.aws.amazon.com/vpc/ and select the us-east-1 region.
4. Select the VPC ID for illumio_lab VPC.
5. Under the VPC details page, select the Flow logs page and click the Create flow log button.
6. Provide the following details in the flow log configuration page:
	- Name for the flow log config
	- Type of traffic to be filtered. For more insights, select All.
	- Time interval. It can be set to 10 minutes.
	- Select **Send to an Amazon S3 bucket** and paste the ARN of the S3 bucket.
	- For the **Log record format, Customize format** then under **Log format**, enable all fields up to and including version 5.

Illumio Steps:

1. Click **Flow Log Access** on the **Onboarding** page to open the Flow Log Access page.
2. Find the account name you want to enable flow logs for & select **Grant Access**.
3. Select the **service account** you created earlier.
4. Click on **Run CFT**, When AWS opens, in the **IllumioServiceAccountSecret** field, input the **secret from the text file** with the service account downloaded earlier when onboarding AWS.
5. Scroll to the bottom, check the box next to **I acknowledge** that AWS CloudFormation might create IAM resources.
6. Click on **Create Stack**.

**Lab Complete**

🧩 Containers
==========

Onboard the Kubernetes Node.

**1) In the k3s console tab, check the node is ready for onboarding**

```run
kubectl get nodes
kubectl get pods -A -o wide
```

The node should show **Ready**, and all pods should show **1/1** and **Running**.

---

**2) Set Firewall Coexistence**

Cilium needs to be configured to coexist with Illumio's iptables rules.

```run
cilium upgrade --version 1.18.6 --set='extraArgs={--prepend-iptables-chains=false}'
```
```run
kubectl -n kube-system rollout restart ds/cilium
```

Re-check the FORWARD chain:

```run
sudo iptables -S FORWARD | head
```

> [!NOTE]
> May take a few seconds — re-run if `CILIUM_FORWARD` isn't at the bottom yet.

---

**3) Create the Cluster Object**

**Settings → Infrastructure → Container Clusters → +Add**. Name: `K3S-LAB`. **Save**. Copy the Cluster ID and Cluster Token.

---

**4) Create the Pairing Profile**

**Servers & Endpoints → Pairing Profiles → +Add**:

- Name: `kubernetes`
- Enforcement: Visibility Only
- Visibility: Denied + Allowed
- Enforcement Node Type: Server VEN
- Initial VEN Version: Current Default
- Labels — Location: `ca`, Environment: `Production`, Application: `kubernetes`

**Save → Generate Key**, save the value.

---

**5) Create the Illumio-values File**

Set your real values as variables (no YAML syntax to get wrong):

Your PCE URL:

```run
PCE_URL="[[ Instruqt-Var key="PCEFQDN" hostname="cloud-client" ]]:[[ Instruqt-Var key="PCEPort" hostname="cloud-client" ]]"
```

Your Cluster ID from step 3:

```
CLUSTER_ID="paste-cluster-id-here"
```

Your Cluster Token from step 3:

```
CLUSTER_TOKEN="paste-cluster-token-here"
```

Your Pairing Profile key from step 4:

```
CLUSTER_CODE="paste-pairing-key-here"
```

Then generate the file:

```run
cat > illumio-values.yaml <<EOF
pce_url: $PCE_URL
cluster_id: $CLUSTER_ID
cluster_token: $CLUSTER_TOKEN
cluster_code: $CLUSTER_CODE
containerRuntime: k3s_containerd
containerManager: kubernetes
clusterMode: clas
EOF
```

**Verify:**

```run
cat illumio-values.yaml
```

---

**6) Deploy with Helm**

```run
helm install illumio -f illumio-values.yaml oci://quay.io/illumio/illumio --namespace illumio-system --create-namespace --version 5.6.1
```
```run
kubectl get pods -A -o wide
```

Verify in the Illumio Console at **Infrastructure → Container Clusters** — cluster shows **"in sync"**.

---

**7) Label the Kubernetes Workload**

**Settings → Infrastructure → Container Clusters → K3S-LAB **, open the **Workloads** tab at the top. Select **host** → **Edit Labels**. Add a **Role** label of `controller` (create the label if it doesn't already exist) → **OK**.

---

**Check your work** (run in the **CloudCLI** tab):

```
check-containers
```

---

**Lab Complete**
<!--
🧩 IR - Prevent
==========

Ransomware Protection

Practical ransomware use cases & high-risk services.

**Scenario**

Ransomware relies on a small set of well-known services to move laterally once it lands on a machine — the **critical-severity** ones are RDP (`3389`), SMB (`445`), MSFT RPC (`135`, optional), and WinRM (`5985`/`5986`). Your jumphosts (`inf-jh01-prd`, `inf-jh02-prd`) are high-value targets — if one is compromised, an attacker will try to pivot to the other, and from there, further into the environment.

> [!NOTE]
> The **Dashboard → Ransomware Protection** page shows this same risky-services data, but can take time to populate on a freshly-built lab — feel free to check it out, but don't wait on it before continuing.

---

**1) Create a policy protecting Jumphosts from lateral movement**

**Segmentation → All Policies → Add → Add from Scratch**:

- Name: `Jumphost-Ransomware-Protection`

Inside the ruleset, add a **Deny Rule**:

- Source: Role `jumpbox`
- Destination: Role `jumpbox`
- Services: `RDP` (3389), `SMB` (445), `MSFT RPC` (135), `WinRM` (`winrm` 5985 **and** `winrm-secure` 5986 — two separate services)

No need to provision this policy in the lab — but in production, once provisioned, it would block jumphost-to-jumphost traffic on every ransomware-critical service, containing lateral movement between `inf-jh01-prd` and `inf-jh02-prd` if one is compromised.

There's no jumphost-to-jumphost traffic in the lab, so you won't see this rule match anything in Explorer — it closes the path *before* the attacker uses it.

---

**Check your work** (run in the **CloudCLI** tab):

```
check-jumpbox-rule
```

---

**Lab Complete**
-->
<!--
🧩 IR - Investigate
==========

Investigate and Contain an Incident

Live traffic investigation and containment.

**Scenario**

An attacker has harvested credentials from one or more endpoints and is using them to move through this environment. The pattern follows a typical chain: **credential harvesting** on endpoints, **RDP** into shared jump infrastructure using those credentials, an **SSH pivot** from the jump host into the application tier, and from there, **unusual traffic** spreading outward — application workloads that have no normal reason to do so suddenly authenticating against domain controllers.

Your job is to find each stage of this chain using **Explore → Traffic**, work out how far it's spread, and contain it using a pre-built Incident Response policy, **15. IR** — currently **disabled** in this environment. It's designed to contain any workload labeled `IR-DIRTYBUBBLE`: an **Override Deny** rule blocks `IR-CLEANBUBBLE` ↔ `IR-DIRTYBUBBLE` traffic in both directions ahead of everything else in the policy; a small set of **Allow** rules keep EDR, forensics, and your recovery team's access open on a contained box; and a broad **Deny** rule blocks everything else — including two contained machines from reaching each other.

There are 4 domain controllers (`acd-dc01-prd` through `acd-dc04-prd`) and 2 jump hosts (`inf-jh01-prd`, `inf-jh02-prd`) in this environment — all 6 are potential targets in this exercise.

---

**1) Enable the containment policy**

**Policies → All Policies**, select the checkbox for **15. IR** → **Enable**. Please ensure all other Policies are disabled for this exercise.

---

**2) RDP — find the credential harvesting landing on the jump hosts**

**Explore → Traffic**. Set Destination to Role `jumpbox`, Service `rdp` (in the Service filter, click **Policy Services** at the bottom of the list first, then choose `rdp`). Note the sources — you should see a wide spread of `win-endpoint-*` and `mac-endpoint-*` workloads all RDPing into `inf-jh01-prd`/`inf-jh02-prd` that don't normally do so. This is the harvested-credential access landing on shared infrastructure.

---

**3) SSH — find the pivot**

Clear Destination, set **Source** to Role `jumpbox`, Service `ssh` (**Policy Services** → `ssh`). This shows the jump hosts reaching *out* into the application tier — the pivot point, not just an entry point. You should find outbound SSH from a jump host to at least one process-tier workload (e.g. `inf-jh01-prd` using `ssh` to connect to the roles in `ca` | `Production` | `ordering`) it doesn't normally reach. You'll likely also see `ssh` from the jump hosts to other roles (`db`, `Web`, `gateway`) in other applications (`payment`, `pos`, `swift`, `ecomm`), e.g. `inf-jh02-prd` to `pay-db01-prd` (Role `db`, Application `payment`) or `swf-gw01-prd` (Role `gateway`, Application `swift`): the same attacker spreading further. All of it is suspicious.

> [!NOTE]
> Check the **First Detected** timestamp on an inbound RDP session vs. the jump host's outbound SSH connections. An outbound SSH connection first detected within minutes (not hours) of an inbound RDP session the jump host doesn't normally receive is the pivot in action, not routine admin activity.
>
> HINT: Use the **Traffic view** and review the **First Detected** column data to compare.

---

**4) Unusual traffic — find where it spread**

Set Destination filters to Role `dc`, Application `ad`. Leave Source blank so every source shows. Group the results by **Applications** and **Roles** (top toolbar). Look for:

- **Kerberos** (`88`) and **LDAP** (`389`) hits from web/processing-tier workloads in applications that have no business reason to authenticate directly against a domain controller — e.g. `pos`, `ordering`, `payment`, `catalog`, `ecomm` workloads, not just `ad`/IT-owned ones
- **DNS** (`53`) queries from database-tier workloads (`*-db*-prd`) straight to a DC — a DB server doing its own DNS lookups against a domain controller is unusual
- Any **SMB** (`445`) hits — SMB to a DC is the highest-priority one to flag, it's the classic ransomware-propagation port

A handful of sources talking to a DC is routine; many *different, otherwise-unrelated* applications suddenly doing so, across all 4 DCs, is the sign this has already spread beyond the initial pivot.

---

**5) Identify a workload to contain**

The jump host itself is the clearest containment target — it's the actual pivot point from steps 2-3, not just a symptom. **Contain `inf-jh01-prd`** (or `inf-jh02-prd`, whichever showed the outbound SSH pivot in step 3).

**Servers and Endpoints → Workloads**, filter for `inf-jh01-prd`, **Edit Labels** → add `IR-DIRTYBUBBLE` → **OK**.

---

**6) Confirm containment**

Wait **a few minutes** after labeling: the PCE takes a little time to apply the new label to the traffic it has already recorded.

**Explore → Map**, select **Draft View** and **re-run** the query (check the **Timestamp** is later than your label change; refreshing Draft View alone keeps the old data). Locate `inf-jh01-prd`, click its line to a Clean application (e.g. `assetmgmt` or `procurement`) and confirm:

- The **Draft Policy Decision** is **Denied** with Policy **Override Deny**: the contained jump host can no longer reach Clean workloads
- The inbound RDP sessions from `win-endpoint-*`/`mac-endpoint-*` and the outbound SSH pivot to the application tier also show as **Denied**
- Only EDR, forensics storage, NTP and Windows Update traffic from the jump host stays allowed

> [!NOTE]
> Use **Draft View**, not Reported View. Reported View shows what actually happened, and `15. IR` is not provisioned in this lab, so it doesn't change. If a line still shows **No Rule**, the Map is using older data: wait a few minutes and re-run it.

---

**7) Revert**

**Labels**, remove the `IR-DIRTYBUBBLE` label from `inf-jh01-prd` → **OK**. Confirm on the Map that normal traffic resumes.

---

**Lab Complete**

---
-->

🛠️ Advanced
===

> [!WARNING]
> These commands are only for use in troubleshooting, if required by the instructor.

Using the CloudCLI Tab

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

To test the deployment process:

```run
BASE="https://$AUTOACCOUNT_PCE_FQDN/api/v2/orgs/$AUTOACCOUNT_ORG_ID"
AUTH="api_${AUTOACCOUNT_APIKEY_ID}:${AUTOACCOUNT_APIKEY_SECRET}"

count() { curl -s -u "$AUTH" "$BASE$1" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))"; }

echo "Labels:            $(count /labels)"
echo "Label Dimensions:  $(count /label_dimensions)"
echo "Pairing Profiles:  $(count /pairing_profiles)"
echo "Workloads:         $(count /workloads?max_results=1000)"
echo "Services:          $(count /sec_policy/draft/services)"
echo "IP Lists:          $(count /sec_policy/draft/ip_lists)"
echo "User Groups:       $(count /security_principals)"

curl -s -u "$AUTH" "$BASE/sec_policy/draft/rule_sets" | python3 -c "
import json, sys
d = json.load(sys.stdin)
rules = sum(len(r.get('rules', [])) + len(r.get('deny_rules', [])) for r in d)
print(f'Rulesets:          {len(d)}')
print(f'Rules:             {rules}')
"
```
