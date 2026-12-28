[Back to All Plugins](../../README.md)

# NHL Tonight

**Version:** `1.3.0` | **Author:** mstanka11 | **Last Updated:** Dec 27 2026, 17:38 UTC

Companion for the NHL Tonight info channel: creates the channel, guide and stream, and keeps the container's settings and channel numbers in sync.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](https://spdx.org/licenses/MIT.html) [![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/mstanka11/nhl-tonight)

![Dispatcharr min](https://img.shields.io/badge/Dispatcharr_min-0.34.0-brightgreen?style=flat-square)

## Downloads

### Latest Release

- **Download:** [`nhl-tonight-latest.zip`](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/nhl-tonight-1.3.0/nhl-tonight-1.3.0.zip)
- **Built:** Dec 28 2026, 15:29 UTC
- **Source Commit:** [`b31da4e`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/b31da4e3474564b1ff6cc153ebc89e7d9ce3f6bd)

**Checksums:**
```
MD5:    a890f5ead6c125fec04d2f9444ea011d
SHA256: d645bbf562790e5615726ec6b2a71cf5a7bf3d21805d89ab1824bb71606d07ce
```

### All Versions

| Version | Download | Built | Commit | MD5 | SHA256 |
|---------|----------|-------|--------|-----|--------|
| `1.3.0` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/nhl-tonight-1.3.0/nhl-tonight-1.3.0.zip) | Dec 28 2026, 15:29 UTC | [`b31da4e`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/b31da4e3474564b1ff6cc153ebc89e7d9ce3f6bd) | a890f5ead6c125fec04d2f9444ea011d | d645bbf562790e5615726ec6b2a71cf5a7bf3d21805d89ab1824bb71606d07ce |
| `1.0.3` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/nhl-tonight-1.0.3/nhl-tonight-1.0.3.zip) | Dec 14 2026, 18:42 UTC | [`70bcaa4`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/70bcaa4eb3ad1e668db3f6cf288519dc36db84f9) | 6aed6c15d5dcae60ae85f3f7b5c4daa2 | 2ce6d0fff86650fec765fa8398cdff19d13f3f3d00415f53ab11c47ecba668dc |

---

**Source:** [Browse Plugin](https://github.com/swvn-dispatch/plugin-repo-dev/tree/main/plugins/nhl-tonight)

**Metadata:** [View full manifest](./manifest.json)

---

## Plugin README

# NHL Tonight

Companion plugin for **NHL Tonight**, a broadcast-style NHL info channel (live scores, matchups, goalies,
standings, goal alerts, music) that runs as its own Docker container and streams MPEG-TS.

**This plugin requires the NHL Tonight container** — install it first:
https://github.com/mstanka11/nhl-tonight

The plugin:
- creates (or adopts) the channel, the custom stream and the XMLTV EPG source, and links the guide;
- makes Dispatcharr the place to configure the channel (theme, music, goal alerts, on-demand, …) and keeps
  the container in sync, including channel numbers of your Teamarr event channels;
- adds buttons for status, refresh, skip track and restart.

Requires Dispatcharr 0.34.0+. Capabilities: `outbound_network`, `persistent_service`.
