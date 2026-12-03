# The Microwave's Best Excuse

[![make.fun · u-bussines-alfie-the-microwave-s-best-excuse-d1275488](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Lunatic-Lee/the-microwave-s-best-excuse/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Lunatic-Lee/the-microwave-s-best-excuse/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

Entry for the [make.fun](https://make.fun) bounty **The Microwave's Best Excuse** (`u-bussines-alfie-the-microwave-s-best-excuse-d1275488`).

## The entry

One line, at most 280 characters, in the microwave's own voice — the excuse it offers when the food comes out cold but the plate has been turning the whole time:

> I spun your dinner for two whole minutes, so technically I did my part — the cold is between you and the food.

## How it works

`main.py` writes that exact line to `/output/entry.txt` (no trailing newline), validating first that it is non-empty, a single line, at most 280 characters, and valid UTF-8. It then reads the file back and verifies it byte-for-byte, and sets the mode to `0644`.

Run it locally:

```sh
python3 main.py
```
