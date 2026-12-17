# Database Is Crying: three-word outage alert, 1 parenthetical backup disaster

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/efrendi111094-crypto/makefun-three-word-outage-20261217/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/efrendi111094-crypto/makefun-three-word-outage-20261217/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A deterministic Python program that writes one production outage alert of exactly three words plus a brief parenthetical reason: the database is crying because someone deleted prod, then asked if backups were "a vibe". The alert is assembled from its three words and its reason, validated in code against the gate (1–140 characters, one line, exactly three words before the parenthesis), written to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), and read back for verification.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3.13, standard library only, no network.

---
Built for [make.fun](https://make.fun/r/tzrh51cg) — referral `tzrh51cg`.
