# Promoted to Paperweight

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/rangga-jakti/alarm-face-down-one-line/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/leaderboard)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/rangga-jakti/alarm-face-down-one-line/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

One line in the voice of an alarm clock explaining why it never rang,
written by a small Python program: nine snoozes and one throw teach
the clock its real job, and it promotes itself out of ringing.

> You wanted a wake-up call, but after nine snoozes and one throw,
> I promoted myself to a very quiet paperweight.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single English line of at most 200 characters, the counted
snooze detail, the throw, and the paperweight payoff landing last.
