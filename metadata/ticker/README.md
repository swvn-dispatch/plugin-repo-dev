[Back to All Plugins](../../README.md)

# Ticker

**Version:** `0.7.00` | **Author:** jstevenscl | **Last Updated:** Dec 28 2026, 07:50 UTC

Dynamic text overlays for IPTV channels — Satellite Radio Now Playing, Sports Ticker, Custom Text, EAS/JAS Weather Alerts

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](https://spdx.org/licenses/MIT.html) [![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/jstevenscl/ticker)

![Dispatcharr min](https://img.shields.io/badge/Dispatcharr_min-0.34.0-brightgreen?style=flat-square)

## Downloads

### Latest Release

- **Download:** [`ticker-latest.zip`](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/ticker-0.7.00/ticker-0.7.00.zip)
- **Built:** Dec 28 2026, 15:30 UTC
- **Source Commit:** [`9ff0572`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/9ff0572996013db47559f3af5d09aca5f805ce59)

**Checksums:**
```
MD5:    1635e3bc28c6bd7c2f8db8365536f389
SHA256: 4d11c5c51af65b9dc829718a0f229fca75e2e93c5ede522473aeff4510c79472
```

### All Versions

| Version | Download | Built | Commit | MD5 | SHA256 |
|---------|----------|-------|--------|-----|--------|
| `0.7.00` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/ticker-0.7.00/ticker-0.7.00.zip) | Dec 28 2026, 15:30 UTC | [`9ff0572`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/9ff0572996013db47559f3af5d09aca5f805ce59) | 1635e3bc28c6bd7c2f8db8365536f389 | 4d11c5c51af65b9dc829718a0f229fca75e2e93c5ede522473aeff4510c79472 |
| `0.6.01` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/ticker-0.6.01/ticker-0.6.01.zip) | Nov 26 2026, 14:05 UTC | [`a34a834`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/a34a834d297e319d33109032c5966013b5347601) | 60f579a448e55f0c8e5a7d7d4b252177 | 7d9d73f8d1b3a33f6b0eae22965a4defac7fead808ad08d44db33841825c72be |
| `0.6.0` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/ticker-0.6.0/ticker-0.6.0.zip) | Nov 18 2026, 23:15 UTC | [`4ac2b53`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/4ac2b53678c99bec97c738193d88450f8d1bc855) | b2f51f0fef6434bf36df22caa88502fe | 9039dbb87f55ccd181f6a1d53eccec4b4d9bcf573c84b2594259cbbf2515c2b7 |
| `0.5.05` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/ticker-0.5.05/ticker-0.5.05.zip) | Oct 28 2026, 13:36 UTC | [`7685d8a`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/7685d8a0bc36087296f3ceff2e766e83fea5f6e6) | c9f9040cad3064c4a0af277e85c931af | 47a3c00a1f27d7398ed1bf54fef56d028f3a3d6c4e2398bfa9129da725c2f005 |

---

**Source:** [Browse Plugin](https://github.com/swvn-dispatch/plugin-repo-dev/tree/main/plugins/ticker)

**Metadata:** [View full manifest](./manifest.json)

---

## Plugin README

# Ticker

Dynamic text overlays for IPTV channels managed by Dispatcharr.

> Renamed from **Tickarr** → **Ticker** as of v0.5.00. This is the same plugin, same
> author, same feature set — just a new name. Existing Tickarr installs are not
> automatically migrated: remove the old `tickarr` plugin folder and install this one
> fresh, then reconfigure your channel mappings.

📖 **[Read the full User Guide](https://github.com/jstevenscl/ticker/blob/master/docs/USERGUIDE.md)** — setup steps, settings reference, and troubleshooting for every feature below.

## Features

- **Satellite Radio Now Playing** — auto-maps Dispatcharr channels to stations and displays the current artist and track, usually within about 20 seconds of a song starting
- **Lineup Check** — reports outdated channel names and numbers, then updates them when you choose to; channels you list are left alone
- **Satellite Radio channel setup** — guide data, sorting by station number, and logos
- **EAS/JAS Weather Alerts (USA + Canada)** — NWS and Environment Canada alert overlays with broadcast-style ticker and attention tone
- **Custom Text** — user-defined static or scrolling text, with always-on or timed display schedules
- **Sports Ticker** — live scores from the ESPN API across 26 leagues and NASCAR, with single-color and multi-color rendering modes

## Screenshots

![Ticker plugin page](https://raw.githubusercontent.com/jstevenscl/ticker/master/docs/screenshots/plugin-page.jpg)

![Lineup Check report](https://raw.githubusercontent.com/jstevenscl/ticker/master/docs/screenshots/lineup-check.jpg)

## Requirements

- Dispatcharr v0.34.0 or later (use Ticker 0.5.x on older versions)

## Documentation

Full setup instructions, settings reference, and troubleshooting: https://github.com/jstevenscl/ticker/blob/master/docs/USERGUIDE.md

## Source

https://github.com/jstevenscl/ticker
