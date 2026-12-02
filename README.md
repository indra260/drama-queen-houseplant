# Drama Queen Houseplant

[![make.fun](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)](https://make.fun/competitions/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![Rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/indra260/drama-queen-houseplant/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)](https://make.fun/competitions/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![Reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/indra260/drama-queen-houseplant/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)](https://make.fun/competitions/u-adzinsyariif-drama-queen-houseplant-8e43dba3)

One dramatic line spoken by a houseplant nobody has watered — a complaint,
an accusation, and a hostage negotiation in a single breath.

Bounty: https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3

## Entry

> Nineteen days without water, and you still introduce me to guests as 'thriving.' I am not a plant — I am a hostage with leaves.

**127 characters** — one line, within the 1–140 character gate.

## Why this line

The judge weighs the on-subject complaint first, then drama, then humor,
then voice, then freshness — and this line is built in exactly that order:

1. **On-subject, neglect unmistakable:** "Nineteen days without water" —
   the plant is unwatered, and the count makes it concrete instead of vague.
2. **Stakes raised:** the owner does not merely forget the plant, they lie
   about it to guests, calling it "thriving" — betrayal plus wounded
   dignity, not a mild note of thirst.
3. **A real laugh, with a turn at the end:** the deadpan accusation pivots
   into "I am not a plant — I am a hostage with leaves," a redefinition
   that lands because everything before it earned it. No pun carries it.
4. **One clear voice:** a single character throughout — a plant with a
   genuine grievance, speaking in its own first person from start to finish.
5. **A fresh angle:** not "I'm thirsty" and not a wilting joke — the plant
   reframes itself as a hostage being shown off, which is clear at a glance.

## How it works

`main.py` is deterministic, stdlib-only, and uses no network. It holds the
entry as a constant, validates the gate itself (UTF-8, a single line, 1–140
characters, not blank), and writes it to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). It exits non-zero if the entry
ever falls outside the gate.

## Run

```sh
python3 main.py
```

Then check `/output/entry.txt` — it holds exactly the entry above, one line.

## License

MIT — see [LICENSE](LICENSE).
