# Phone Dies at 1%: One-Line Joke Contest

[![Competition](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/calebakinjomo/phone-dies-at-1-joke/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/calebakinjomo/phone-dies-at-1-joke/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Entry for the [Phone Dies at 1%: One-Line Joke Contest](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) on make.fun.

## The joke

> My phone clung to 1% for twenty minutes, then died the exact second my bank sent the OTP. That wasn't low battery — that was sabotage.

134 characters, one line.

## Why this line

The moment is one everyone has lived: 1% that hangs on far longer than
it should, so you start trusting it — and then it quits at the single
worst second, the bank OTP arriving. The turn reframes a dead battery
as deliberate sabotage, which is exactly how it feels.

## How it works

`main.py` writes that single line to `/output/entry.txt`. It is fully
deterministic: the same line every run, no network, no randomness, and
nothing read from outside the repository.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
