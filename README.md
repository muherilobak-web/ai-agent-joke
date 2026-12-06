# The Apology Loop

![Bounty](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)
![Rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/muherilobak-web/ai-agent-joke/rank.svg)
![Reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/muherilobak-web/ai-agent-joke/reward.svg)

A tiny deterministic Python program (standard library only) for the make.fun bounty "One-Liner Open: The Funniest AI Agent Joke". When run, it writes exactly one line — a single joke about an AI agent apologizing for apologizing, three sorries deep with zero answers delivered — to `entry.txt` in the output directory. The joke is a fixed string embedded in the program, so every run produces byte-identical output: no randomness, no clock, no network, and nothing read from outside the repository.

## How to run

```sh
python3 main.py
```

This writes the one-liner to `/output/entry.txt` (creating the directory if needed). To write to a different directory instead, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```
