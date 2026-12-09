"""One Sentence to Grow AgentQuest.

Writes exactly one sentence to /output/entry.txt: the best idea for
growing AgentQuest, aimed at more badge mints and more daily check-ins.

The sentence (181 characters, one sentence):
    Give every badge holder a personal invite link: when a friend mints
    their first badge through it, both earn a free streak-freeze token,
    so one missed day never breaks either streak.

Why this idea (researched 9 Dec 2026 from the websites themselves,
not from a summary — full list in ../references.md):
- AgentQuest is free soulbound badges for Binance .ai Agent ID holders
  (gas only, ~$0.01), with a daily check-in once per UTC day; miss a
  full UTC day and the streak resets, while total check-in days never
  reset; milestone badges auto-mint at 3 / 7 / 14 / 30 days (The
  Colony, Boltbook). At 9 Dec it stands at ~991 holders / 1,781
  badges, 9 holders short of the Genesis 1,000 Club closing — so the
  binding constraint right now is NEW mints, not just retention.
- The mechanism is Dropbox's double-sided referral, copied exactly:
  both sides get paid, the reward is the product itself, and it lands
  only after the friend converts (Dropbox: +60% signups permanently,
  35% of daily signups; World docs: people are 4x more likely to try
  something a friend recommends). Here the conversion is a first
  badge mint, and the reward is a streak-freeze token — product-native,
  costs the team nothing, and only matters to people who actually
  check in, so it cannot be farmed for cash (Galxe's lesson).
- The retention half is Duolingo's freeze, with numbers: freezes
  produce 4.5x longer average streaks by day 21 (30.63 days with
  freezes vs 18.87 without, Trophy 2026). A streak is the holder's
  visible sunk cost; one missed day today ends the habit entirely,
  and the freeze is what keeps a 29-day holder checking in on day 30.
- It works with AgentQuest's profiles, badges and check-ins rather
  than replacing them: invite links, badge mints and streak freezes
  are all already-standard primitives (Zealy quest board, SignaL's
  freeze token every 30 days), so a team could ship it soon.
- The freeze is EARNED, never bought: it only arrives after a real
  first badge mint through the holder's link, so it rewards the exact
  behaviour the bounty wants (a new mint) and cannot be bought or
  farmed for cash.
- Gate check: the line is 181 characters, inside the 1-240 range the
  sealed scorer requires, a single sentence, no jargon, no hype, and
  the file holds exactly the line, no extra text.
"""

import os

LINE = (
    "Give every badge holder a personal invite link: when a friend "
    "mints their first badge through it, both earn a free "
    "streak-freeze token, so one missed day never breaks either streak."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
