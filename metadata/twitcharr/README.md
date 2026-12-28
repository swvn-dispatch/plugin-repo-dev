[Back to All Plugins](../../README.md)

# Twitcharr

**Version:** `1.4.5` | **Author:** eliasbruno124-dev | **Last Updated:** Dec 22 2026, 12:24 UTC

Twitch live-TV plugin for Dispatcharr with automatic channels, streams, XMLTV guide data and Streamlink playback.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](https://spdx.org/licenses/MIT.html) [![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/eliasbruno124-dev/Twitcharr)

## Downloads

### Latest Release

- **Download:** [`twitcharr-latest.zip`](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.4.5/twitcharr-1.4.5.zip)
- **Built:** Dec 28 2026, 15:30 UTC
- **Source Commit:** [`3932874`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/39328748a507cba7cc4c1e4f6ef9cd1e68077265)

**Checksums:**
```
MD5:    9af105035543e1cc0d17ff9cdc239752
SHA256: 567534fb054f5cd15b2fc598d1aa43a4375306facf52ba9122c2e2c1bc9ac7c7
```

### All Versions

| Version | Download | Built | Commit | MD5 | SHA256 |
|---------|----------|-------|--------|-----|--------|
| `1.4.5` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.4.5/twitcharr-1.4.5.zip) | Dec 28 2026, 15:30 UTC | [`3932874`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/39328748a507cba7cc4c1e4f6ef9cd1e68077265) | 9af105035543e1cc0d17ff9cdc239752 | 567534fb054f5cd15b2fc598d1aa43a4375306facf52ba9122c2e2c1bc9ac7c7 |
| `1.4.4` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.4.4/twitcharr-1.4.4.zip) | Dec 09 2026, 18:43 UTC | [`beeda22`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/beeda220d17773ed305efd686faba2356b612be4) | a511a90602b756a0f345f5442fa3d348 | 0eee26d9755a64db5c46355730d9d1c6586356af1e7a45c83476e31c8c9152b4 |
| `1.4.3` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.4.3/twitcharr-1.4.3.zip) | Dec 09 2026, 13:19 UTC | [`86f26d8`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/86f26d85760dfd64dd3c161ecfb86e2b0383d851) | 9bcc9e6bb861601f2ec9348787b28df9 | f49b9ac121567a28e57e85209a7468e28a054093f2e76d839dc1b75f5aae1132 |
| `1.3.9` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.3.9/twitcharr-1.3.9.zip) | Dec 02 2026, 19:08 UTC | [`19061d2`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/19061d23b53498ccd5e278cd4e120b757e6a3239) | 9995fd10c7a18dfa481145e99a15f87c | ed33970232ab729ba6f9e3dcc7ce208346fc80ed1da866cf235bd2a9a6dd6083 |
| `1.3.6` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.3.6/twitcharr-1.3.6.zip) | Nov 26 2026, 14:05 UTC | [`ed1acee`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/ed1acee5669ce54d8bfea734a307ee0af393d81d) | 04cabc4c67f33b518f31b572c5aa98fa | 5da26f8baa49c502701907060ebb1de1c245950f8a1e8c1393d767db07960891 |
| `1.3.3` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.3.3/twitcharr-1.3.3.zip) | Nov 12 2026, 17:17 UTC | [`dd6e1fa`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/dd6e1fa8b36604c630c2b6afdd6cd349283002ec) | 8c3d32792c0e03a60bb89f1af79f0367 | f3e1074dc88bd077abc088fb588fa8523c9064fdc6651512baea91683f52753a |
| `1.3.2` | [Download](https://github.com/swvn-dispatch/plugin-repo-dev/releases/download/twitcharr-1.3.2/twitcharr-1.3.2.zip) | Oct 28 2026, 13:36 UTC | [`2d65eb1`](https://github.com/swvn-dispatch/plugin-repo-dev/commit/2d65eb13b1ad72210ca517520c9d0608d2dc342b) | 17f1938563ab3f718ce3248fe1d6f98e | 25a6d12b33e6001973aa115449f0483a55594cc2a0adb1c39322cdfe1f7df3aa |

---

**Maintainers:** eliasbruno124-dev | **Source:** [Browse Plugin](https://github.com/swvn-dispatch/plugin-repo-dev/tree/main/plugins/twitcharr)

**Metadata:** [View full manifest](./manifest.json)

---

## Plugin README

# Twitcharr

Twitcharr adds Twitch live streams to Dispatcharr as TV channels. It creates channels, streams, XMLTV guide data, and a StreamProfile from Twitch usernames, URLs, or discovery rules.

The plugin uses anonymous Twitch metadata and does not require a Twitch login, OAuth token, Client ID, Client Secret, or Twitch API key. Playback requires Streamlink in the Dispatcharr container.
