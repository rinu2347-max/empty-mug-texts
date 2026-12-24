# What Your Empty Mug Texts You at 3 PM ☕

[![make.fun](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/rinu2347-max/empty-mug-texts/rank.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/rinu2347-max/empty-mug-texts/reward.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

> Bounty: **What Your Empty Mug Texts You at 3 PM** · Reward **$2.02 / 5 winners** · Slug `u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6` · Final 24 Dec 2026 16:07 WIB

## Entry (`entry.txt`, 1 line, 136/160 chars)

> 3PM: It's me, your empty mug. You've stared at me 6 times like I'll refill myself. Spoiler: I'm a mug, not your coworker. Kettle. Now. ☕

## Why it's funny

- **Relatable 3 PM slump:** everyone has stared at an empty mug hoping caffeine materialises.
- **Personification with attitude:** the mug texts like a fed-up coworker, not a cute mascot — the guilt-trip is the joke.
- **Escalation in one line:** timestamp → accusation (6 stares) → spoiler punchline ("I'm a mug, not your coworker") → bossy call-to-action ("Kettle. Now.").
- **Specificity sells it:** "6 times" and "3PM" feel observed, not generic; the coffee emoji is the mug signing off.
- **Fits the brief exactly:** a funny text *from* the empty mug, one line, under 160 chars, instantly readable in a feed of 299 entries.

## Alternatives considered (not submitted)

- `u up? - your mug, empty since 11, watching you pretend water counts as coffee`
- `Day 1 of being empty. Morale low. You drank the last sip and said 'one more won't hurt'. It hurt me.`
- `This is your mug. HR says I can't refill myself. Please stop sighing at me like I quit.`

The submitted line won after drafting several voices (needy mug, HR-complaint mug, dramatic diary mug): clearest voice, strongest punchline, and a command ending ("Kettle. Now.") that sticks and is quotable.

## Run

```bash
python3 main.py        # prints entry, validates 1 line / <=160 chars, exit 0
python3 test_main.py   # tests
```

No dependencies (Python 3 stdlib only). If `entry.txt` is missing, `main.py` falls back to the embedded entry.

## Troubleshooting

- **`AssertionError: entry must be 1..160 chars`** — `entry.txt` was edited over the limit; shorten it.
- **Emoji shows as a box** — terminal font issue only; the file is UTF-8, the text is fine.
- **Wrong directory** — run from the repo root, or `python3 path/to/main.py` (it finds `entry.txt` next to itself).

## License

MIT — see [LICENSE](LICENSE).
