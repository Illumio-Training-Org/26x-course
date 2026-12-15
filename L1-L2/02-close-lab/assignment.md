---
slug: close-lab
id: klh1h8w5ust0
type: challenge
title: Close Lab
teaser: Read this before ending your session
tabs:
- id: wy1xe1xll00w
  title: CloudCLI
  type: terminal
  hostname: cloud-client
  cmd: bash
- id: yx2fyqvxgubu
  title: lnx-01
  type: terminal
  hostname: lnx-01
  cmd: bash
- id: pggpblzu7e0g
  title: win-01
  type: terminal
  hostname: win-01
- id: gzt1kv4nx5p7
  title: lnx-02
  type: terminal
  hostname: lnx-02
  cmd: bash
- id: tklzsg5079sz
  title: win-02
  type: terminal
  hostname: win-02
difficulty: ""
timelimit: 0
enhanced_loading: null
---
> [!WARNING]
> **ONLY CONTINUE IF YOU WANT TO CLOSE THE LAB**

If you got here by mistake, go back: click **Overview** at the top of the screen, then re-open **Illumio L1/L2 Lab** and finish today's exercises.

Closing the lab permanently ends this session. The PCE org and all four VMs are destroyed, including your notes in **Support Pages**. To keep them, click **Copy all my cases** in that tab first and paste them into a document on your own computer. There is no way to resume once this happens.

---

**To close the lab** (only when you are completely finished, and have told your instructor):

1. In the **CloudCLI** tab, run:

```run
close-lab
```

2. Type **YES** to confirm.
3. Click **Check** at the bottom of this page.

If you click **Check** without doing steps 1 and 2, you just see a reminder message and your lab keeps running.
