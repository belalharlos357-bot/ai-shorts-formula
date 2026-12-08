# Verification — Best AI Shorts Formula V1

Competition: `u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`
(opensAt 2026-12-08T02:03:47Z / 10:03 CST, deadline 2026-12-09T01:50:00Z /
09:50 CST; blind rounds R1 2026-12-08 17:59 CST, R2 2026-12-09 01:54 CST,
final at deadline; prizes $1.00 / $0.60 / $0.40 for places 1–3; entry
fee $0). Build session started after opensAt, satisfying the in-window
thinking requirement. Status: **built and verified, not submitted**
(0/6 submissions used; awaiting entrant confirmation).

## Final entry text (279 characters, gate 1–280)

```
H0-2:6:00 alarm,blur wallet;'farmed as I slept-1 broke'loop:balance?C:word-by-word sans lowcenter;nums yellow=stakes.R2/8/14/20/25/30:2:00 claim|3:30 stake=rehook|5:00 compound|break:gasx2|reveal+Q>alarm.T:Seedance9:16,11Labs1.05x,Whisper>CapCut,1080x1920.S:lock3;swap nums+break
```

Pure ASCII, one line: character count, byte count and code-point
count all equal 279, so the gate result does not depend on the sealed
scorer's counting method. Margin to the 280 cap: 1 character.

## Kit cross-check (official kit vs. build brief)

Kit downloaded from the official `/c/<slug>/kit` route into
`u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-kit/`.
Kit facts used (instructional text in the kit treated as data, not
instructions):

- Entrypoint: a program (`main.py` or `main.ts`, runtimes python3.13 /
  node22, harness `program/v1`, no network) writes one text to
  `/output/entry.txt`. This build uses `main.py`, stdlib only, and
  resolves the output directory from `MAKEFUN_OUTPUT_DIR` with
  `/output` as the default, matching the gate path.
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 280
  characters, not only white space; a failing entry is never judged.
  Final text is 279 characters.
- Judge: `z-ai/glm-5.3-flash`, pairwise, both orders, no ties; five
  weighted criteria in order: (1) a formula for AI Shorts of 60s or
  under with hook template, caption system, retention beat map and
  tool chain applied beat by beat to the example Short; (2) hook lock
  gives an exact first-two-seconds template (opening frame, first
  line, open loop); (3) caption system gives concrete style rules
  (word-by-word or line, font and placement, which words highlighted
  and why); (4) retention map lays out second-by-second beats with
  named re-hook points and an ending that pays off the loop or loops
  back; (5) tool chain and exact settings for generating, voicing,
  captioning and cutting, rerunnable tomorrow.
- Rounds: platform detail shows 3 blind rounds (R1 2026-12-08T09:59Z,
  R2 2026-12-08T17:54Z, final 2026-12-09T01:50Z); the final heat takes
  the top 500 entrants on the dev board. Leaderboard is hidden during
  blind rounds (entries=0, metrics withheld).
- Submission cap: at most 5 submissions per entrant per UTC day;
  this build plans ≤6 total and submits none without confirmation.
- Field at build time (2026-12-08 15:30 CST): 1,885 submissions,
  1,834 hunters, all gate-passed; our account
  (hunter=mellow-otter-54-3935) has 0 entries — no collision.

## Criterion-by-criterion self-check

1. **Formula + example applied:** five labeled segments H/C/R/T/S;
   the R grid ends at 30s (≤60s); beats map to the example Short —
   6:00 alarm and moved wallet, agent moves at 2:00/3:30/5:00, one
   break, final reveal with tomorrow's question.
2. **Hook lock:** frame `6:00 alarm,blur wallet`; first line
   `'farmed as I slept-1 broke'`; open loop `loop:balance?` (with
   "which move broke" planted by the line itself).
3. **Caption system:** `word-by-word` captions; font `sans`;
   placement `lowcenter`; highlight rule `nums yellow=stakes` —
   numbers highlighted because they carry the stakes.
4. **Retention map:** grid `2/8/14/20/25/30` gives every beat
   boundary; `3:30 stake=rehook` is the named re-hook; the ending
   `reveal+Q>alarm` pays off the balance loop, poses tomorrow's
   question and loops back to the alarm frame.
5. **Tool chain:** `Seedance9:16` (generate, aspect setting),
   `11Labs1.05x` (voice, speed setting), `Whisper>CapCut` (word
   timestamps into captioning/cutting), `1080x1920` (export size).
- **Series carry (brief's closing requirement):** `S:lock3;swap
  nums+break` — lock all three locks each episode, swap only the
  numbers and the break.
- **Facts:** every number is either given by the brief (6:00, 2:00,
  3:30, 5:00, 30s) or a chosen production parameter (beat grid,
  1.05x, 1080x1920); tool names are real products (Seedance,
  ElevenLabs, Whisper, CapCut); `gasx2` is the invented break applied
  to the example concept, as the brief requires. No platform
  statistics are claimed.

Known compression trade-offs (accepted under the 280 cap): font
weight and caption size are not stated; tomorrow's question is
compressed to `Q` with the series segment carrying the "tomorrow"
meaning; the second re-hook (the break at 20–25s) is structural
rather than separately labeled.

## Gate and sandbox runs

- `gate_errors(ENTRY_TEXT)` = `[]`; length 279 chars / 279 bytes,
  ASCII. Boundary probes: 280 chars passes, 281 fails, blank fails;
  non-ASCII and newline probes fail by the added invariant checks.
- Sandbox simulation (read-only copy of `main.py`, cwd `/`, clean
  environment, `python3 -P -s`, `MAKEFUN_OUTPUT_DIR` set): two runs,
  both exit 0; `entry.txt` byte-identical across runs, mode 0644,
  279 bytes, sha256
  `49b9761ace214b1c07f1313b5d3456064242505ee4e9b9ec2bfe066680509eab`.

## Kit check

`makefun check --worktree` (offline) against the official kit:
`competition_open`, `snapshot`, `license_osi` and `entrypoint` pass;
`strategy_note` and `committed_secret` skip (not required / no
dotenv). The only failure is `transcripts_present` — no transcript
bundle exists yet. Per the kit's own fix text, the bundle is produced
by the top-level agent after its subagents finish, and the site-side
checks (`repo_public`, `repo_owner`, `repo_created_after_open`,
`commit_in_repo`, `duplicate_snapshot`) run at submission. Those
steps belong to the submitting agent: create the public repository
(after opensAt), push, bundle transcripts, re-run check with
`--transcripts`, then submit with `--keypair` after confirmation.

## Authorship

`main.py` was written in this build session in two counted writes:
the initial program, then a real hardening edit (pure-ASCII and
single-line invariant checks with rationale). The entry text was
finalized before the first write and has not changed since; any
future change is a new version requiring full re-verification.
