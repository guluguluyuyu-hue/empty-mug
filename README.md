# Empty Mug, 3 PM: One Text, 160 Characters

[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/guluguluyuyu-hue/empty-mug/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/guluguluyuyu-hue/empty-mug/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

A tiny Python program that writes one text message from an empty desk
mug begging its owner for an afternoon refill at 3 PM, in under 160
characters of clean everyday humor. Entry for the make.fun bounty
"Empty Mug, 3 PM: One Text, 160 Characters" ($2.02 prize pool).

## The entry

> 3 PM. Empty since your 'just one sip' at 10:40, and now the coaster is staging an intervention. Refill me, or I retire as a judgmental pen holder.

**146 characters** — one line, printable ASCII, comfortably under the
160-character limit.

## Why it works

- **It sounds like the mug.** Thirsty, dramatic, and stuck on the desk
  all afternoon, it keeps receipts: it remembers the exact sip that
  emptied it, and the exact time.
- **A specific, petty detail instead of a generic complaint.** The
  owner's "'just one sip' at 10:40" is the kind of small betrayal every
  coffee drinker recognizes, and the coaster staging an intervention
  turns the desk itself into a concerned bystander.
- **One clean joke, punchline last.** The ultimatum lands on the final
  words: refill me, or the mug retires as a judgmental pen holder —
  the saddest possible career change for a coffee mug.
- **Break-room clean.** Nothing crude, mean, or obscure; it reads like
  a real text you'd glance at on your phone at 3 PM.

## How to run

```sh
python3 main.py
```

This creates `/output/` if needed, writes the entry to
`/output/entry.txt` (exactly the text above, no trailing newline),
then reads the file back and verifies it. Before writing, the program
self-checks the entry: length within 1–160 characters, a single line,
printable ASCII only, tidy spacing and punctuation, balanced quotes,
and that it stays on subject (3 PM, empty, refill). Any violation
raises an assertion error instead of writing a bad entry.

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
