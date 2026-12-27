# Connection History

[![Downloads](https://img.shields.io/github/downloads/matelv-x/Connection-History/total?label=downloads)](https://github.com/matelv-x/Connection-History/releases)

Adds Connection History UI/API using the current final-patches installer.


## Install

Clone or unzip this add-on into `/home/pi`, then run:

```bash
cd /home/pi
rm -rf Connection-History
git clone https://github.com/matelv-x/Connection-History.git
cd Connection-History
chmod +x history.sh restore-history.sh
sudo ./history.sh /home/pi/sg1_v4
sudo systemctl restart stargate.service
```

## Restore / uninstall

```bash
cd /home/pi/Connection-History
sudo ./restore-history.sh /home/pi/sg1_v4
sudo systemctl restart stargate.service
```

## What it changes

- Adds or repairs the Connection History page.
- Adds a Retro Smart Connection History page at `/retro/history.html`.
- On SG1 v4 with the Spoken Messages mailbox installed, adds views for all
  events, text messages and images. **Refresh Data** fetches sent and received
  history in place. If a sent-history request still fails after retrying, the
  page reloads once and restores the filters. Gates without the mailbox keep
  the standard call history.
- The Retro history page serves the same update to Safari and FramelessWindow
  on macOS, Windows x64/ARM64 and Android.
- Combines retained call history with current FAN availability, search and
  sorting without changing the dialing protocol.
- Shows online FAN gates absent from retained outgoing history and FAN gates
  whose latest outgoing attempt failed but which are online again.
- Keeps normal Call History read-only; `DIAL` appears only in those two
  actionable views and hands off to the existing Retro speed-dial page.
- Preserves complete 7/8/9-symbol addresses, using exact address matching
  first, a unique compatible 6+ symbol prefix second and unique IP last.
- Supports `HISTORY_STYLE=current` and `HISTORY_STYLE=kristian`.
- Imports previous connection events from `/home/pi/sg1_v4/logs/milkyway.log` on first install when the add-on history file is empty.
- Shows and stores all recorded connection history without the previous 100/250 event limit.
- Shows inbound gate type as `FAN`, `LAN`, `STANDARD`, or `UNKNOWN` instead of using `INBOUND` as the Type value.
- Repairs the unfinished original/first-boot SG1 inbound dialing-log hook so incoming wormholes are recorded.
- Adds restore cleanup for installed history files.

## Attribution and originality

Original base project: StargateProject SG1 software from the BuildAStargate/Jordan/Kristian/Jonnerd project lineage.

Additional source/idea credit: Feature idea by matelv-x/Codex over StargateProject dialing log behavior.

Retro UI credit: When this add-on patches Retro navigation/menu links, those Retro UI files come from the Polklabs project:
https://github.com/polklabs/stargate-retro

matelv-x/Codex modification: this repository adds SG1 v4 connection-history pages/API and only adds compatible links into the Polklabs-derived Retro UI when that UI is present.

Smart Retro history concept and initial client prototype: Jan. Integration,
full-address compatibility corrections and action-scope refinement:
matelv-x/Codex, reviewed and accepted by Jan.

How much is copied or changed: Script-based patch with embedded/fallback logic; it modifies selected runtime and web files only.
