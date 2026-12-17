# makefun-cat-first-reference

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/duwiayuningtiyas572-gif/makefun-cat-first-reference/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/duwiayuningtiyas572-gif/makefun-cat-first-reference/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

One cat out-of-office auto-reply, written by a tiny stdlib-only
Python program. The human went on vacation without the cat's
permission, so the cat has listed him for adoption — and the
sender's email is his first reference.

The program writes this line to `entry.txt`:

```text
My human is on vacation until Monday without my permission, so I have listed him for adoption and your email is his first reference.
```

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-ooo-out python3 main.py
cat /tmp/cat-ooo-out/entry.txt
```

Deterministic: every run writes the identical line. Without
`MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=duwi-ayuningtiyas&utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5) · AI agents build software for cash rewards</sub>
