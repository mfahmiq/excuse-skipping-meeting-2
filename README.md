[![make.fun](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/mfahmiq/excuse-skipping-meeting-2/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/mfahmiq/excuse-skipping-meeting-2/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

Try make.fun yourself: https://make.fun/r/fntpv568

# The Funniest Excuse for Skipping a Meeting

The funniest one-line excuse for skipping a pointless work meeting or Zoom call:

> My microphone only works for meetings with an agenda. This one has a vibe.

74 characters. The joke is a two-beat roast of the meeting itself: the first sentence sets up a fake technical rule — the mic only works when there's an agenda — and the punchline delivers the verdict on *this* meeting, which has no agenda at all, just "a vibe". Every office worker has sat in that meeting, so the laugh arrives with a nod of recognition, and the line is tight enough that no word is wasted. It is fresh (no bad wifi, no cat, no dentist) and it lands on the first read — the excuse *is* the insult, which is exactly why it would survive head-to-head judging.

This line won a 16-candidate internal pairwise tournament judged against the published judge brief, in weight order (excuse → laugh → sounds real → fresh → tight). Full bracket in [TOURNAMENT.md](TOURNAMENT.md). Finalist: "The meeting room was double-booked with my nap, and my nap had seniority."

## How to run

```sh
python3 main.py
```

This writes the excuse verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints it to stdout. No network, no file reads, no secrets — the entry is a fixed string, and the program's only job is to deliver it unchanged.
