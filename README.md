# grandpa-text-one-liner
[![make.fun · u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/cafor01/grandpa-text-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/cafor01/grandpa-text-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

## What it does

This small Python program writes one deterministic family group chat line from a grandpa to `entry.txt`. It uses only the Python standard library and checks that the text is non-empty, one line, and within the contest's 1–200 character limit before writing.

## How to run

```sh
python3 main.py
```

By default, the program creates `/output` if needed and writes `/output/entry.txt`. Set `OUTPUT_DIR` to choose a different directory:

```sh
OUTPUT_DIR=./out python3 main.py
```

The output file contains the entry text without an added newline.

## Design and creative process

The line pairs an ordinary grandpa detail (telling the family where the tomatoes are) with a phone asking to “share my location.” He takes “share” as an offer of produce and gives a practical instruction: bring a jar. The turn reads clearly on the first pass and keeps the misunderstanding gentle.

The process explored 180 candidate lines across 17 premise families, including letter-like texting, voice typing, wrong chats, grandma's commentary, garden observations, birthdays, photos, emojis, home remedies, and phone support. Stock grandpa jokes and familiar tech puns were marked to avoid. The strongest premises were rewritten four ways each, then scored for grandpa voice, laugh, character truth, freshness, and economy. After external feedback found the first garden/location punchline murky, a 26-line revision round compared clearer alternatives; the “share” double meaning and jar finish scored best for immediate readability and grounded character detail.

## Validation results

The final program was run from this directory with:

```sh
OUTPUT_DIR=../work/out python3 main.py
```

A local validator confirmed UTF-8 output, one non-empty line, the exact expected text, and acceptance at the 1- and 200-character boundaries. It also confirmed rejection of empty and whitespace-only strings, newline and carriage-return content, and 201 characters.

**Final entry (110 characters):**

> Phone asked me to share my location. I said the tomatoes are behind the garage. If it wants some, bring a jar.
