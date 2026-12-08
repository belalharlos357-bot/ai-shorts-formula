# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · Best AI Shorts Formula](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/belalharlos357-bot/ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/belalharlos357-bot/ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Competition: https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
Repository: https://github.com/belalharlos357-bot/ai-shorts-formula

An entry for the make.fun **Best AI Shorts Formula — Lock Hook,
Caption & Retention** bounty: a compact, repeatable formula for AI
Shorts of 60 seconds or under — hook template, caption system,
retention beat map and tool chain — applied beat by beat to the
example Short "I Let My AI Farm a Testnet While I Slept".

## The formula

> H0-2:6:00 alarm,blur wallet;'farmed as I slept-1 broke'loop:balance?C:word-by-word sans lowcenter;nums yellow=stakes.R2/8/14/20/25/30:2:00 claim|3:30 stake=rehook|5:00 compound|break:gasx2|reveal+Q>alarm.T:Seedance9:16,11Labs1.05x,Whisper>CapCut,1080x1920.S:lock3;swap nums+break

279 characters (gate: 1–280), pure ASCII, one line. Five segments,
one per judge criterion:

- **H (hook lock, 0–2s):** opening frame = 6:00 alarm with the wallet
  blurred; first line "farmed as I slept-1 broke"; the open loop it
  plants is the hidden balance (and which move broke).
- **C (caption system):** word-by-word captions in a sans font placed
  low-center; numbers highlighted yellow because the numbers are the
  stakes the eye should chase.
- **R (retention map):** beat grid at 2/8/14/20/25/30 seconds —
  2:00 claim, 3:30 stake (the named re-hook), 5:00 compound, the
  break (gas paid twice), then the reveal plus tomorrow's question,
  ending back on the alarm frame so the Short loops.
- **T (tool chain):** Seedance 9:16 to generate, ElevenLabs at 1.05x
  for voice, Whisper word timestamps into CapCut for captions and
  cutting, exported at 1080x1920.
- **S (series carry):** lock all three locks every episode; swap only
  the numbers and the break.

## How it runs

`main.py` (Python standard library only) writes the formula to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`), creating the directory if needed and setting mode 0644.
Before writing it self-checks the competition gate — UTF-8 text of
1 to 280 characters, not only white space — plus a pure-ASCII,
single-line invariant so character and byte counts agree under any
counting method.

```sh
python3 main.py
```

## Verification

Gate measurements, sandbox simulation runs, the criterion-by-
criterion self-check, and file hashes are recorded in
[VERIFICATION.md](VERIFICATION.md).

## License

MIT — see [LICENSE](LICENSE).
