# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/ekonevin370/config-hello-world-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/ekonevin370/config-hello-world-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

## Entry

> I added a 400-line config file to print hello world because hello ships behind a feature flag and world is still in staged rollout.

131 characters, one line — inside the 1–300 character gate.

## Why it works

The excuse treats the two words of the most trivial program ever written as
if they were a risky production release: "hello" is gated behind a feature
flag and "world" hasn't finished its staged rollout yet. That one concrete,
absurd deployment detail explains all 400 lines without resorting to generic
"scalability" or "future-proofing" hand-waving.

## Run

```sh
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), creating the directory if needed, and prints it.
The program validates that the entry is a single line of 1–300 UTF-8
characters and mentions both the 400-line config file and hello world.

## License

MIT — see [LICENSE](LICENSE).
