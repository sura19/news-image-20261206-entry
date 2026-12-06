# BUILD REPORT — news-image-20261206 ("The World in One Day")

- **Built:** Sunday 6 December 2026, ~07:30–07:45 WIB (session started after the
  competition opened at 07:00 WIB).
- **Competition:** news-image-20261206, deadline 8 Dec 2026 07:00 WIB.
  Free entry, $100 prize, 50 paid places, escrow LIVE (submit with --keypair).
- **Repo (for the main agent to create):** `sura19/news-image-20261206-entry`.
  Upload ONLY these six files: `entry.png`, `main.ts`, `draw.py`, `README.md`,
  `LICENSE`, `REPORT.md`. Do NOT upload `RESEARCH-BRIEF.md` or `prompt.txt`
  (working files in this directory, not part of the entry).

## Files

| File | Bytes | sha256 |
|---|---|---|
| `entry.png` | 187,755 | `df9e762878b6b5e86f270e28f1a70c1f526ab789e95532e158a40d0275897e95` |
| `main.ts` | 2,886 | `7aa028cee263cc89ef9b159eb76deccba136ebfdb68844df6b9e8c1dbe6fe9f2` |
| `draw.py` | 19,118 | `492a58171ae471f820308df628e606f8871c8c5ef6b228dd54f1b9ddc960dd66` |
| `README.md` | 2,670 | `07dfccbd25d15950c409b983deb744088690f4fbe00eb60ad51c5af62114ac02` |
| `LICENSE` | 1,063 | `a01534a53779a8106b506b4d5c9db1ea759c02252190ccf3675e751335eef27b` |
| `REPORT.md` | — | (this file) |

`entry.png`: 1024×1024 RGB, under the 1 MiB limit.

## Determinism (Node 22 v22.23.5, `~/workspace/tools/node-v22.23.5-linux-x64/bin/node`)

`main.ts` run twice from working directory `/` into two different output
dirs (`/tmp/news060-r1`, `/tmp/news060-r2`), and once more after the
`main.ts` revision plus once with an empty `MAKEFUN_OUTPUT_DIR` (falls back
to `/output`, as the grader provides it). Every run exited 0 and every
output was byte-identical to the committed `entry.png` (same sha256
`df9e7628…`). The only stderr was Node's harmless EnvHttpProxyAgent
experimental warning. `grep -iE 'python|child_process|execFile|spawn|exec\(|fetch\(|http' main.ts`
returns no matches: `main.ts` uses only `node:crypto`, `node:fs`,
`node:path`, `node:url` — it copies the image, nothing else.

`main.ts` was written from scratch in this session and then genuinely
revised in a second message (empty-`MAKEFUN_OUTPUT_DIR` fallback +
`statSync`/`isFile` source guard), so it comes from ≥2 messages.

## Fonts

DejaVu Sans + DejaVu Sans Bold (`/usr/share/fonts/truetype/dejavu/`).
All text measured with `font.getbbox` before drawing; the final render
reports zero overflows.

## Visual check (builder)

- Full image viewed at 1024px and downscaled to 300px wide: header date and
  subtitle legible at 300px; all 9 scene titles legible; all 9 scenes, 13
  briefs, DATE CHECK strip and footer fit inside 1024×1024; nothing clipped
  at any edge (footer ends y≈1023).
- Fix cycles: (1) 5 captions/titles too wide for their boxes — shortened
  (Hadjar cap, Ashes cap, Gambia cap, derby cap, SMAT title);
  (2) F1 cars redrawn (helmets + wheels now visible below the body);
  (3) Ashes bat redrawn (angled blade); (4) SMAT "BARODA v ANDHRA" label
  given a dark backing so it reads over the floodlight beam.
- Remaining nits: scene art is schematic flat shapes (as in the 5 Dec
  entries); the chess board is a 4×4 corner with the names beside it.

## Stories — 9 scenes + 13 briefs = 22 story units, ~40 facts

Every date below was verified by the MAIN AGENT to its original source
(this builder added no story and changed no date or fact). Rule applied:
"happened, or was first reported, on Sunday 6 December 2026 in any time
zone". Items marked TODAY were scheduled for 6 Dec; outcomes were not yet
known at draw time and none is invented.

### Drawn scenes

| # | Story | Source |
|---|---|---|
| 1 | F1 Abu Dhabi GP finale TODAY 17:00, Yas Marina, 58 laps; Hadjar (Red Bull) on maiden pole, beats champion Antonelli; Red Bull v McLaren level 456 pts for 3rd | formula1.com, stats-data.com |
| 2 | World Chess Championship Game 10 TODAY 15:00 CET, Geneva; Gukesh (White) v Sindarov; Sindarov leads 5½–3½ after Game 9 drawn Fri 4 Dec | chess.com |
| 3 | Ashes 2nd Test Day 4 TODAY, Brisbane; England resume 134-6, trail by 43; Root 138, Starc 77 + 6-75; Stokes 4* & Jacks 4* | Cricbuzz day-3 report, ANI dateline "Brisbane, December 6" |
| 4 | Gambia presidential election count; results due TONIGHT; marble voting into drums; 1.15m voters; Barrow seeks 3rd term | AP, Reuters |
| 5 | ITTF Mixed Team World Cup final TODAY 20:00, Chengdu: China v Japan; bronze Germany v South Korea 13:30 | Wikipedia event page, Eleven |
| 6 | North London derby TODAY 16:30: Tottenham v Arsenal; also Newcastle–Sunderland & Everton–Fulham 14:00 (PL Matchweek 14) | NBC Sports, eplnews.com |
| 7 | SMAT final TODAY 16:30 IST, Nagpur: Baroda v Andhra; Baroda chase 3rd title (first since 2013-14); Andhra's first final | IANS, Khel Now |
| 8 | Modi: 61st DGP/IGP conference day 2 at IISER Tirupati; temple visit in Madurai ~16:45 | PMO release via Hindu Business Line |
| 9 | Lyon Fête des Lumières, day 2 (festival 5–8 Dec) | event listing |

### Briefs (all 6 Dec)

La Liga (Osasuna–Elche, Athletic–Real Madrid, Getafe–Valencia,
Atlético–Real Betis) · Serie A (Genoa–Torino, Lazio–Atalanta,
Juventus–Udinese, Milan–Parma) · Bundesliga Revierderby Schalke–Dortmund ·
Ligue 1 (Troyes–Lyon, Marseille–Nice) · NFL Week 14 (Bills at Patriots,
49ers at Giants, Texans at Steelers SNF) · NBA (Lakers at Thunder headline)
· Cape Town SVNS day 2 · Mont-Tremblant Ski World Cup day 2 · Singapore
Marathon final day · Art Basel Miami final day · Asia Artist Awards day 2,
Kaohsiung · Doha Forum closes today ("Redefining Global Trust") · Markets:
Bitcoin ~$43k Sunday morning (Binance 00:10 UTC) after losing $50k Fri and
$45k Sat — worst week since 2020, about −25% (worded as a Sunday snapshot).

### DATE CHECK strip — 20 stories checked and excluded

Fort Hood execution (5 Dec) · Fujian tunnel fire, 26 dead (4 Dec) · Reko Diq
hostage deaths (reported 5 Dec) · F-16 down near Hormuz (4 Dec) · MI6 chief's
600k claim (5 Dec) · UN Hormuz comment (5 Dec) · Saudi–Houthi response
(5 Dec) · China satellite test (reported 4 Dec) · TSMC Arizona fab (4 Dec) ·
Waltz press secretary (4 Dec) · Ebola 12,550 cases (WHO bulletin 4 Dec, data
2 Dec) · Kyiv strike, 2 dead (night of 4–5 Dec) · S. China Sea water cannon
(5 Dec) · Greece tax portal offline (5 Dec) · Gaza storm wave 3 (5 Dec) ·
Araghchi at Doha (5 Dec) · Chelsea 3–0 Liverpool (5 Dec) · Spain PP+Vox 184
seats (30 Nov) · Ecuador floods, 34 dead (30 Nov) · Kim–Xi talks (1–2 Dec).

Trap notes (not in the image): Ebola's numbers are 2 Dec data in a 4 Dec WHO
bulletin; the Kyiv strike was Fri night 4 Dec into Sat 5 Dec (2 dead in Kyiv,
17 injured — a competitor's "kill 10 overnight" is wrong on the toll too);
the water-cannon incident and statements were Sat 5 Dec (a Reuters "Dec 6"
dateline is the filing time); the Australia heatwave's news peg is the 1–2 Dec
forecast and Sydney's 41.7° on Fri 4 Dec, so it is not used; the FIFA World
Cup draw was 5 Dec 2025, not a Dec 2026 story at all.

## What the main agent still has to do (not done by this builder)

Create the public GitHub repo `sura19/news-image-20261206-entry` (after
opening — already open), upload the six files above, bundle this builder
session, and submit with the keypair (escrow is LIVE, $100).
