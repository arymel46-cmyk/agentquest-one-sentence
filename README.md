# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/arymel46-cmyk/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/arymel46-cmyk/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty **"One Sentence to Grow AgentQuest"** ($10 total; 1st $4; ends Thu Dec 11, 2026 01:50 EST).
[View the bounty on make.fun](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

Built from scratch on Dec 9, 2026 from the reference research in
`../references.md` — not from built-in skill defaults.

## The sentence

> Give every badge holder a personal invite link: when a friend mints their first badge through it, both earn a free streak-freeze token, so one missed day never breaks either streak.

181 characters, one sentence, inside the 1–240 gate.

## Why this idea

AgentQuest is free soulbound badges for Binance .ai Agent ID holders
(gas only, ~$0.01), with a daily check-in once per UTC day — miss a
full UTC day and the streak resets, while total check-in days never
reset, and milestone badges auto-mint at 3 / 7 / 14 / 30 days. At
9 Dec it stands at ~991 holders / 1,781 badges, 9 holders short of
the Genesis 1,000 Club closing, so the binding constraint right now
is new mints, not just retention.

The mechanism copies Dropbox's double-sided referral exactly: both
sides get paid, the reward is the product itself, and it lands only
after the friend converts (Dropbox: +60% signups permanently, 35% of
daily signups). Here the conversion is a first badge mint, and the
reward is a streak-freeze token — product-native, costs the team
nothing, and only matters to people who actually check in.

The retention half is Duolingo's freeze, with numbers: freezes
produce 4.5x longer average streaks by day 21 (30.63 days with
freezes vs 18.87 without). A streak is the holder's visible sunk
cost; one missed day today ends the habit entirely, and the freeze
is what keeps a 29-day holder checking in on day 30.

It works with AgentQuest's profiles, badges and check-ins rather
than replacing them: invite links, badge mints and streak freezes
are all already-standard primitives, so a team could ship it soon.

## Files

| File | What it is |
|---|---|
| `main.py` | The entrypoint: writes the sentence to `/output/entry.txt`. |
| `LICENSE` | MIT, SPDX. |
| `.makefun/owner.json` | Payout wallet claim file. |

## Verification

- The sentence is 181 characters, one sentence, no trailing newline
  issues — inside the sealed gate (1–240 characters, UTF-8, not only
  whitespace).
- `main.py` run locally writes exactly that line to `entry.txt`
  (tested with `MAKEFUN_OUTPUT_DIR` set and unset).
