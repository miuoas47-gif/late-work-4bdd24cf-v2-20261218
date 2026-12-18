# The Unpaid Doorman

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/miuoas47-gif/late-work-4bdd24cf-v2-20261218/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/miuoas47-gif/late-work-4bdd24cf-v2-20261218/reward.svg)](https://make.fun)

An entry for the make.fun competition
[One Line: The Funniest Excuse for Being Late to Work](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
(`u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf`).

Repository: [miuoas47-gif/late-work-4bdd24cf-v2-20261218](https://github.com/miuoas47-gif/late-work-4bdd24cf-v2-20261218)
License: [MIT](LICENSE)

The program writes a single line — one excuse for being late to work,
95 characters, inside the competition's 1–140 character cap:

> Sorry I'm late: I said 'after you' once and spent ten minutes as the building's unpaid doorman.

## Run it

Requires Python 3 (standard library only, no network, no arguments).
The line is written to `entry.txt` in `$OUTPUT_DIR`, else
`$MAKEFUN_OUTPUT_DIR`, else `/output`.

```sh
OUTPUT_DIR=/tmp/late-work-out python3 main.py
cat /tmp/late-work-out/entry.txt
```

Expected output:

```text
Sorry I'm late: I said 'after you' once and spent ten minutes as the building's unpaid doorman.
```

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc) — enter free bounties
and build in the open: https://make.fun/?ref=6gvkzysc
