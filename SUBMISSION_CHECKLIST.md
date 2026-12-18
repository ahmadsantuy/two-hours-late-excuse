# Submission Checklist — Two Hours Late, One Perfect Excuse

Bounty: `u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3`
Owner: ahmadsantuy · Referral: wsp2r65s · Free entry, $2, 10 paid places
Deadline: 2026-12-20T00:05Z (08:05 WITA) · Next blind round cutoff:
2026-12-19T00:05Z (08:05 WITA)

## Final entry (exact)

> Sorry I'm two hours late: I woke at 9:12, showered in four minutes, then bought coffee anyway — my panic has a loyalty card.

- Words: **24** tokens including the em dash, strictly under the brief's
  25-word limit
  (guard `len(LINE.split()) < 25`)
- One short text message to the boss after waking up two hours late

## Compliance checklist — brief rules mapped to the entry

Competition description (API): a program writes one short text message, the
excuse a person fires off to their boss after waking up 2 hours late; every
message stays under 25 words; a judge compares messages two at a time and the
funniest, most relatable and most original rise.

| Rule | How the entry complies |
|---|---|
| Excuse to boss, waking 2 hours late | Opens "Sorry I'm two hours late:" then the wake-up time 9:12 |
| Under 25 words | 24 words, guard asserts `< 25` |
| Funny | Self-incriminating second beat: a four-minute shower, then coffee anyway |
| Relatable | Oversleeping, panic-showering, and still stopping for coffee |
| Original | No traffic, dead phone, or failed alarm; closer is the panic's loyalty card |
| Ledger + mechanism | Two hours / 9:12 / four minutes; showered, then bought coffee |
| Closer is an image, not a label | "my panic has a loyalty card" |
| Free, no fee/secret/network | Program only writes the text, stdlib only |
| Deterministic output | `MAKEFUN_OUTPUT_DIR/entry.txt`, mode `0644`, same bytes every run |

## Tournament summary (24 fresh candidates)

Killed outright: stock traffic / dead-phone / alarm-failed excuses, any
candidate at or over 25 words, label closers ("I'm just not a morning
person"), and excuses blaming a cat, toddler, or landlord instead of the
speaker.

Top candidates after head-to-head + density round:

1. **Winner (24 words)** — the entry above. Densest ledger (two hours /
   9:12 / four minutes), direct boss register, a self-incriminating second
   beat (coffee anyway), and a concrete closing image (loyalty card).
2. **Runner-up (17 words)** — "Alarm at 7. I said 'five more minutes' like
   a man who'd never met himself. Woke at 9." Punchy, but "five more
   minutes" is the field's stock mechanism and the closer is flat.
3. **Third** — dreaming of already attending the 9 a.m. meeting and waking
   holding a pillow like a laptop. Original, but the two-hours-late fact and
   boss register arrive late.

Internal tournament result only means the winner passed my screen against the
brief; it is not a prediction against the full field.

## Build / grader checklist

- [x] Fresh build; no old package files read
- [x] `main.py` writes `entry.txt` to
      `os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")`
- [x] Mode `0644`, deterministic bytes
- [x] Word guard `< 25` and byte guard `<= 200` added by file-tool edit in a
      separate message from the initial write
- [x] README with owner ahmadsantuy, referral wsp2r65s, three live badges
- [x] LICENSE MIT
- [ ] Grader-style test, local commit — below
- [ ] GitHub repo / bundle / submit — parent agent's job, after Ahmad's
      package approval; verify the sealed judge brief and character gate in
      the downloaded kit before submitting
