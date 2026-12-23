# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

## The entry

`main.py` prints one line, deterministically, and nothing else (plus a
trailing newline):

> I kept your lucky left sock: you stuff me past max load, run Heavy Duty, and never clean my filter, so the sock is my service fee.

**Character count: 130** (limit 160). One line, no title, no quotation marks
around the line, no explanation after it.

## The decisions

- **Which sock:** the owner's *lucky left sock* — a specific, personal sock
  with a superstition attached, so losing it actually stings. "Lucky" makes
  the theft petty and personal instead of generic.
- **Which cycle blamed:** *Heavy Duty* — the machine names the exact cycle
  it was forced to run, which is also the machine's own voice: only the
  machine would cite its cycle by name.
- **Which owner habit resented:** two, stacked for the grudge — stuffing the
  drum *past max load* every time, and *never cleaning the filter*. Both are
  things a real owner does and a real machine would hold against them.
- **Why this detail:** the brief weights concrete detail and image first.
  "Lucky left sock", "max load", "Heavy Duty" and "filter" are four concrete
  anchors in one line, and the resentment is a specific grudge, not a vague
  "it got lost" mystery.
- **Punchline placement:** "so the sock is my service fee" lands in the
  back half (the final 33 characters), turning the theft into a transaction
  the machine feels owed — the turn the joke saves for the end.
- **Voice:** first-person throughout ("I kept…", "you stuff me…", "my
  service fee"), so it reads as the machine settling a score, not the owner
  narrating.

## How it works

`main.py` holds the line as a single constant and prints it. No randomness,
no input, no date or time dependence — the output is byte-identical on every
run. It also writes the same line to `/output/entry.txt`, which is where the
make.fun harness reads the entry from; if that path is not writable, stdout
still carries the entry.

## Verification

Run twice and compared byte-for-byte: identical.

- Output sha256: `666f8c65c3a7d76b0f6473afc0aad6a47379e7fc8e865663dd191cfe08cf49f1`
- Character count: 130 (line only, excluding the trailing newline)

## Sources

- Bounty brief: "The Funniest One-Line Excuse Your Washing Machine Gave for
  Eating One Sock" (make.fun competition
  `u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf`).
- The line itself is original, composed fresh for this entry from the brief
  alone. No other entry's files were read.

## License

MIT, copyright Daniel Ari Hutapea, 2026. See `LICENSE`.
