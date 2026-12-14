[Back to All Plugins](../../README.md)

# IPTV Checker

**Version:** `1.26.3480123` | **Author:** PiratesIRC | **Last Updated:** Dec 14 2026, 01:39 UTC

A Dispatcharr Plugin that goes through a playlist to check IPTV channels

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](https://spdx.org/licenses/MIT.html) [![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin)

![Dispatcharr min](https://img.shields.io/badge/Dispatcharr_min-v0.34.0-brightgreen?style=flat-square)

## Downloads

### Latest Release

- **Download:** [`iptv-checker-latest.zip`](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.3480123/iptv-checker-1.26.3480123.zip)
- **Built:** Dec 14 2026, 18:42 UTC
- **Source Commit:** [`8df4120`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/8df4120c096526a89ca5cbc0b6a0d3289e5e3a89)

**Checksums:**
```
MD5:    6b45952163efa14b6c7dcdf1b71b3fb8
SHA256: 5faf0761ec2a6097588a891530428cffaa209f8c3e1cb2b7d914e4158e883f7a
```

### All Versions

| Version | Download | Built | Commit | MD5 | SHA256 |
|---------|----------|-------|--------|-----|--------|
| `1.26.3480123` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.3480123/iptv-checker-1.26.3480123.zip) | Dec 14 2026, 18:42 UTC | [`8df4120`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/8df4120c096526a89ca5cbc0b6a0d3289e5e3a89) | 6b45952163efa14b6c7dcdf1b71b3fb8 | 5faf0761ec2a6097588a891530428cffaa209f8c3e1cb2b7d914e4158e883f7a |
| `1.26.3401200` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.3401200/iptv-checker-1.26.3401200.zip) | Dec 08 2026, 13:55 UTC | [`dc92307`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/dc9230749c6a699aaf1b78608aa81adfcac8fd08) | dfb01cfe12d96d9e25dd013fe289d4e0 | f1cec7e72b4ea782e1fe4bcd39f66504961eab17fa31d3db4dbea524dfdf6620 |
| `1.26.3302104` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.3302104/iptv-checker-1.26.3302104.zip) | Dec 02 2026, 19:08 UTC | [`8754fb3`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/8754fb34044158b4eb98e9f87739ab178b282e03) | b7b100c80ee88a7f650f8e0dfe64cad6 | 11bb87c067c66837b5383760b21df5005d66d4f06ecec608fc79fd2aabd1025f |
| `1.26.3262133` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.3262133/iptv-checker-1.26.3262133.zip) | Nov 26 2026, 14:04 UTC | [`94a0f44`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/94a0f446dd708f749444c8523d2afd1cee714333) | bb8982de6f848f6d5166ca9bac756eeb | 6f9074357bbeab17e9ca40c0324e9ac262a8c4f46a26db3f0eb62962c7628aa6 |
| `1.26.3121307` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.3121307/iptv-checker-1.26.3121307.zip) | Nov 12 2026, 17:17 UTC | [`d28367c`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/d28367c11c81c1972e20db28f0aa9ec371f00945) | 4c78b0cb51428d968ca74dd84eaa3e9a | c0e1752e3cc31ad862bbd50be95c2af169f89cd93c1d6bd06fbd1b5b9f4e96ed |
| `1.26.2901902` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/iptv-checker-1.26.2901902/iptv-checker-1.26.2901902.zip) | Oct 28 2026, 13:35 UTC | [`06c0d38`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/06c0d380e674e99b7fa98e5e0cf7b4914dd78eee) | faca88cf2cfb2ace4ed681e9bd75af80 | dfa15b723017d12efcb0855ca15dffebaac6c2aa30bc286556c01fdc87b31c9e |

---

**Source:** [Browse Plugin](https://github.com/swvn-dispatch/plugin-repo-dev/tree/main/plugins/iptv-checker)

**Metadata:** [View full manifest](./manifest.json)

---

## Plugin README

## Check IPTV stream status, analyze stream quality, and manage channels based on results

## Warning: back up your database first

This plugin renames, moves and can permanently delete channels. Before using it,
**[make a backup of your Dispatcharr database](https://dispatcharr.github.io/Dispatcharr-Docs/troubleshooting/?h=backup#how-can-i-make-a-backup-of-the-database)**.

## What it does

Probes every stream behind your channels with `ffprobe`, records what it finds, and lets you act on
the result.

It answers three questions per stream, and keeps them apart because acting on the wrong one
deletes channels that work:

- Alive. The stream plays. Resolution, framerate, codecs and bitrate are recorded and synced
  back into Dispatcharr so the channel menu can show them.
- Dead. The stream does not play, or it plays but shows nothing worth watching: a blank picture,
  a frozen picture, silence, or a fixed-duration placeholder file. Those last four are opt-in. A separate opt-in setting reports Yes or No for closed captions on each stream in the results CSV.
- Skipped. The checker could not judge it. That covers a provider rate-limit response, a
  radio station with no video track, and hosts `ffprobe` cannot read at all. **Skipped is never
  treated as dead**, so nothing destructive touches a stream that was merely throttled.

**A channel is judged by all of its streams, never by one of them.** Most channels carry a primary
and one or more backups, and Dispatcharr fails over between them. A channel is only reported dead
when **every** stream failed, so one dead backup never marks a working channel for deletion.

Other things it does:

- Scheduled checks, including overnight windows that pause at a set time and resume where they
  left off on the next window.
- An HTML report written to `/config/iptv_checker/report.html` (or to `/data/plugins/_shared/newsflasharr/iptv-checker/` when `/config` cannot be written), grouped by what you should do
  about each finding, and optionally emailed through the
  [Newsflasharr](https://github.com/PiratesIRC) plugin. It is one self-contained file that fetches
  nothing from the internet, so it reads the same in a mail client and on a television browser, and
  it follows a light or dark theme on its own.
- CSV export with a preamble that says what the run did before it says how it was configured, so
  every run leaves a record. Old exports can be deleted automatically after a number of days you
  choose.
- Rename, move, restore and delete actions. Only deleting is irreversible, and only that button is
  red.
- Self-healing: a channel that comes back to life is renamed back and moved to its original
  group automatically.

## Requirements

- Dispatcharr v0.34.0 or newer, with channels and groups already configured. The plugin uses the
  0.34 plugin manifest, so Dispatcharr 0.33 and earlier cannot install this release; stay on
  v1.26.3121307 there.
- `ffprobe` in the container, and `ffmpeg` as well if you enable blank-screen, frozen-video or
  silent-audio detection.
- `pytz` for the scheduler, which is normally already present.

```bash
docker exec dispatcharr which ffprobe
docker exec dispatcharr which ffmpeg
```

No API credentials are needed. The plugin runs inside Dispatcharr with direct database access.

## Install

1. Log in to Dispatcharr and go to **Plugins**.
2. Click **Import Plugin** and upload the release zip.
3. Enable the plugin.

**To update**, delete the old plugin in the Plugins page, restart the container
(`docker restart dispatcharr`), then import the new zip. Your settings are preserved.

## Quick start

1. Pick groups in **Channel Groups** and set **Channel Groups Mode**. Leave the list empty to check
   every group. Entries such as `US:*` pick every group whose name starts with `US:`.
2. Click **Validate** to confirm the plugin can see your groups. It reports how many groups will be
   checked.
3. Click **Load Groups**, then **Start Check**.
4. Click **View Status** to follow the check. It shows progress while the check runs and the last results once it finishes. **Email Report** sends the full report.

## Documentation

**[Full user guide](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin/blob/main/docs/USER-GUIDE.md)** covers every setting and button, the detection modes,
scheduling and windowed runs, the HTML report and email delivery, and troubleshooting.

- [Development workflow](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin/blob/main/DEVELOPMENT.md)
- [Release notes](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin/releases)

## Versioning

Calver `1.26.{DDD}{HHMM}`, being the UTC day-of-year and UTC hour-minute, matching the Lineuparr,
Channel-Mapparr and EPG-Janitor plugins. Releases before `1.26.1081815` used semver.

## Contributing

Issues and pull requests are welcome. When reporting a problem, please include your Dispatcharr
version, the relevant container logs
(`docker logs dispatcharr | grep "IPTV Checker"`), and the exact error text.

Contribution steps, the CI gates, and how updates reach the Dispatcharr plugin marketplace are in
[DEVELOPMENT.md](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin/blob/main/DEVELOPMENT.md).

## Disclaimer

This plugin makes bulk changes to your channel database, including permanent deletion when you
enable it. Test on a small group first, keep a database backup, and read what an action says it will
do before confirming it.

## Where IPTV Checker keeps its files

The plugin's private state is kept in a data folder that Dispatcharr creates for it under
`/data/plugins/_data/`. The folder is named after the install: `iptv_checker` for a folder install and
`iptv-checker` for an install from the Plugin Hub. In this guide `<data folder>` means that folder.

| What | Where |
|---|---|
| Last results, loaded channels, windowed resume state, original groups for Restore | `<data folder>` (`results.json`, `loaded_channels.json`, `pending_resume.json`, `channel_state.json`) |
| Streams checked so far in a check that has not finished | `<data folder>` (`results_partial.jsonl`) |
| Streams-checked tally and the record of how far it was copied | `<data folder>` (`stream_counts.jsonl`, `stream_counts.offsets.json`) |
| Anonymous usage install id and timing | `<data folder>/usage/iptv_checker/` |
| Scheduler owner record, reload flag, fired-minute claims | Beside the data folder: `/data/plugins/_data/iptv_checker.scheduler.pid`, `iptv_checker.scheduler_reload.flag` and the folder `iptv_checker.fire_claims/` |
| Progress file | Beside the data folder: `/data/plugins/_data/iptv_checker.progress.json` |
| Report fallback, used only when `/config` cannot be written | `/data/plugins/_shared/newsflasharr/iptv-checker/` (the folder Newsflasharr reads) |
| HTML report, dated copies and report CSV | `/config/iptv_checker/` (unchanged) |
| CSV exports | `/data/exports/` (unchanged, shared with other plugins) |

The files beside the data folder always use the folder key `iptv_checker`, whatever the install route,
so every Dispatcharr worker finds the same owner record and claims. "Delete data" on uninstall removes
the data folder only. The files beside it and the report folder are left in place.

**Moving from the old layout.** The first start of this release copies each old `/data/iptv_checker_*`
file into its new place. It only copies: a file that already exists in the new place is kept, and no old
file is deleted or changed. While this release keeps the old layout, a worker on this release also reads
the old owner record, reload flag and fire claims, so a worker still running the previous release does
not start a second scheduler or fire a minute twice. The carry-over record is `migrated.json` in the data
folder. Its `failed` list should be empty.

**Progress mirror.** While the old layout is kept, every progress write also goes to
`/data/iptv_checker_progress.json`, because Stream-Mapparr reads that exact path to stand aside while a
scan runs. Point Stream-Mapparr at `/data/plugins/_data/iptv_checker.progress.json` and remove the mirror in
the release after this one.

**When the old files are safe to delete.** Only when `migrated.json` has an empty `failed` list and no old
file has changed since the `time` recorded in it. An old file that keeps changing means a worker still runs
the previous release.

## Anonymous usage counts

The Streams Checked and Active Installs badges count every install that leaves
the "Share anonymous usage counts" setting (on by default) ticked and runs at
least one action or check. When an action or check finishes, at most once an
hour, or ten minutes after the last report when a check has just checked
streams, the plugin sends this plugin's Streams Checked total and a random id
for this plugin on this install to the plugin author's counter at
plugin-stats.dpas.workers.dev. The server stores that id with the total and the
date of the last report. The connection shows the server your public IP
address; the server uses it only to limit abuse and does not store it in its
database, though when an install first registers it keeps a salted one-way hash
of it (of its /64 block for IPv6) for up to three days. Cloudflare, which hosts
the server, keeps its own request logs. No names, channels, streams, URLs,
providers or settings are sent. The figures are self-reported by installs and
capped by the server, not verified. Untick the setting to stop sending; this
install's figures are deleted from the server the next time an action or check
finishes after you untick. Details: [User Guide](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin/blob/main/docs/USER-GUIDE.md#anonymous-usage-counts).

## License

MIT. See [LICENSE](https://github.com/PiratesIRC/Dispatcharr-IPTV-Checker-Plugin/blob/main/LICENSE).
