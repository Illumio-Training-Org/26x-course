# ! 26.x - Change Control

I built this track so the team has one permanent record of **changes requested** and **changes made** to the
26.x Instruqt content, without anyone needing to use GitHub.

## How it works

- The lab has one container (`changes`) and one tab, **Change Control** (port 8080).
- At boot, `setup-changes` clones the private repo `Illumio-Training-Org/26x-change-control`.
- Every Save writes one JSON file in `changes/`, rebuilds `CHANGELOG.md`, commits and **pushes at once**.
  If GitHub can't be reached, the entry is kept in `/root/.cc-pending.json` and retried every 30 s; the page
  shows "Not synced yet" until it is pushed.
- Two labs saving at the same moment: one file per entry, so no merge conflicts; a rejected push is
  re-fetched and retried (up to 4 times) straight away.
- The page refreshes from GitHub at most every 10 s, and before **Mark as done**.

## Credential

The Instruqt team secret `CC_GIT_CREDENTIAL` holds either:
- a fine-grained GitHub token (`github_pat_...`), resource owner `Illumio-Training-Org`, repository access
  **only** `26x-change-control`, permission **Contents: Read and write**; or
- a base64-encoded SSH deploy key with write access (deploy keys are currently disabled in the org).

## Editing

Edit `src/change-control.py` (the page and sync) or `src/setup-head.sh` / `src/setup-tail.sh` (boot), then run
`./build.sh` to rebuild `track_scripts/setup-changes`, then `instruqt track validate` and `instruqt track push`.
To test locally, point it at any git repo: `CC_REPO_DIR=<clone> CC_PENDING=/tmp/p.json CC_PORT=18081 python3 src/change-control.py`.
