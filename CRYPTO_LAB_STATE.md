# CRYPTO_LAB_STATE.md

## Status

Healthy — audited end-to-end on 2026-12-04; experiments verified mathematically correct, one arithmetic error fixed in note 02, all changes pushed to `origin/main` (last updated 2026-12-04).
**2026-12-06 (session 11 — bridge to the rebuilt knowledge center): the lab now links the published knowledge center.** The corporate site's post-quantum knowledge center (destroyed with the unpushed sessions-8-10 work by a sandbox recycle, rebuilt this session as chantier 54 — 13 pages x EN/FR at `/pqc`) includes a tutorial page, "A post-quantum TLS lab you can run this week", that cites this repository as the branch's experiment home. The ecosystem footer now points back at it: "The knowledge center - run the TLS lab yourself" -> harchsecurity.tech/en/pqc/tutorial (verified live 200 before the link shipped). One line, one link, no other change - the charter separation holds (no code shared, no product claims).

**2026-12-06: the Vercel project exists (founder imported the repo) but served 404 at `/` — the whole repo root was served as static root, so the page only resolved at `/site/index.html`. Fixed at repo level: `vercel.json` added at the repository root — `outputDirectory: site` encodes in code the runbook's « Output Directory: site, no build command », plus ecosystem-standard security headers. Production domain `lab.harchsecurity.tech` still unassigned (DNS ready, project must claim it — owner dashboard action).**

## What the project is

The mathematical research laboratory of the HarchCorp Cryptographic
Intelligence & Post-Quantum Readiness branch: charter-governed research notes
(RSA foundations, factorization state of the art, Shor's quantum threat, PQC
standards timeline, research directions), two protocol-governed experiments
(sieve + Miller–Rabin; the public factorization record rendered as data), and a
single static page (`site/index.html`) destined for `lab.harchsecurity.tech`.
Strictly non-operational: no product code, no discovery tooling, no attack
capability. Shares no code with any other HarchCorp repository (separation
charter, `charter/CHARTER.md` rule 4).

## Content map

| Path | Role |
|---|---|
| `README.md` | Lab overview, research program table, four charter rules in short |
| `charter/CHARTER.md` | The four rules (no attack claims / isolated experiments / public sources / separation from commerce) + enforcement |
| `experiments/EXPERIMENT_PROTOCOL.md` | What experiments may/may not do; stdlib-only, no network, deterministic or seeded; PR review gate |
| `experiments/sieve_and_primality/sieve_and_primality.py` | E1 — sieve of Eratosthenes + Miller–Rabin on self-generated integers (seed 20261203) |
| `experiments/records_table/records_table.py` | E2 — hardcoded public record table rendered as text; per-step bits/year deltas |
| `research/01-rsa-foundations.md` | RSA vs factoring vs RSA problem; proven/assumed table; estate mapping |
| `research/02-factorization-state-of-art.md` | Algorithm timeline (GNFS L_n[1/3]), record curve RSA-140→RSA-250, extrapolations labeled |
| `research/03-shor-quantum-threat.md` | Shor 1994; resource estimates (Gidney–Ekerå ~20M qubits); HNDL rationale |
| `research/04-pqc-standards-timeline.md` | FIPS 203/204/205, HQC, NIST IR 8547 deadlines (2030/2035) |
| `research/05-research-directions.md` | Standing questions Q1–Q5, working rules, questions deliberately not chased |
| `site/index.html` | Static lab page (no build step), dark theme, links to notes/charter/ecosystem |
| `.github/workflows/ci.yml` | CI: runs E1 + E2, checks `site/index.html` present |
| `.gitignore` | `experiments/**/out/`, `__pycache__/`, `*.pyc`, `.DS_Store` |
| `LICENSE` | Proprietary, source-available for review |

## What works

- Both experiments run clean on Python 3.12.16 (exit 0), stdlib only, no network.
- E1 sieve verified against naive trial division for all limits 0..1200;
  `sieve(10**6)` = 78,498 primes, largest 999,983 (both match known values).
- E1 Miller–Rabin verified against sympy on edge cases (negatives, 0, 1, 2, 3,
  4, small primes/composites), five Mersenne primes (up to 2^127−1), twelve
  Carmichael numbers (incl. 252601 = 41·61·101, whose smallest factor bypasses
  E1's small-prime prefilter) — all correctly classified; 2,300 random
  cross-checks vs `sympy.isprime` with zero mismatches.
- E2 table internally consistent: every bit length plausible for the published
  digit count (463/140d, 512/155d, 663/200d, 768/232d, 829/250d); all record
  dates and effort figures match note 02.
- Charter compliance: no imports beyond `random`/`time`; no code shared with
  engine/app repos; no secrets/tokens anywhere (grep scan clean); `.gitignore`
  matches the protocol's `out/` rule; both experiments deterministic or seeded
  (seed 20261203; MR default rng 0xC0FFEE).
- Site: all internal anchors resolve; all six repo-path links point at existing
  files; clean UTF-8; no broken character entities.
- CI does run both experiments (`python3 experiments/...`) plus a site presence
  check — matches the protocol's claims.
- GPG signing verified working (`git log --show-signature -1` → "Good signature
  from Vitalcheffe").

## What is broken or incomplete

- Nothing broken. Incomplete: GitHub issues/PRs could not be inspected (see
  blockers); external references (nist.gov, arXiv, harchsecurity.tech) not
  fetch-verified from the sandbox (internal consistency only).

## Work completed this session

1. `fix(hero mobile) : padding horizontal 1.25rem rétabli sur .hero (le shorthand « padding:5rem 0 3.5rem » écrasait celui de .wrap à spécificité égale) — mesuré en production : h1 à x=0 sur 375px, texte collé au bord ; vérifié post-fix : gouttière 20px.` — 2026-12-06.
2. `deploy(racine) : vercel.json — outputDirectory « site » codé en dur dans le dépôt ; corrige le 404 racine du projet Vercel (la page ne se servait qu'à /site/index.html) ; en-têtes de sécurité alignés sur l'écosystème (nosniff, Referrer-Policy, X-Frame-Options) ; état consigné ici.` — 2026-12-06. Experiments E1/E2 re-run locally (exit 0) before push.

### Previous session (2026-12-04)

1. `38c61ecaf52bee812bada58becd3d8f3ac34880b` — `fix(note-02) : corrige ~66
   bits en ~61 bits (RSA-768 à RSA-250)`. Provable arithmetic error in
   `research/02-factorization-state-of-art.md`: 829 − 768 = 61, confirmed by
   E2's own output line `step 4: +61 bits over 11 years`. No conclusion
   rewritten; only the number corrected.
2. `2dca3d1c5764cce56ec069a28fd986dc14918673` — `fix(records-table) : taux
   bits/an non défini quand deux records tombent la même année`. E2 printed
   `+49 bits over 0 years (0.0 bits/yr)` for RSA-140 (1999-02) → RSA-155
   (1999-08) — a misleading "zero rate" for a 49-bit gain in six months; now
   prints `rate undefined`.
3. This file, `CRYPTO_LAB_STATE.md`, added at repo root.

## Tests & verification

| Command | Result |
|---|---|
| `python3 experiments/sieve_and_primality/sieve_and_primality.py` | exit 0; 78,498 primes ≤ 10^6, largest 999,983; MR runs 64/256/1024-bit candidates |
| `python3 experiments/records_table/records_table.py` | exit 0; table renders; steps now `+49 same year (rate undefined)`, `+151/6yr (25.2)`, `+105/4yr (26.2)`, `+61/11yr (5.5)` |
| `python3 /home/z/my-project/scripts/agent6_verify.py` | ALL CHECKS PASSED (sieve vs trial division 0..1200; π(10^6); MR vs sympy: edges, Mersenne primes, 12 Carmichaels, 2,300 randoms — 0 mismatches; record-table plausibility; note-02 delta) |
| `test -s site/index.html` | present & non-empty |
| Link/anchor/encoding scan of `site/index.html` (scripted) | all anchors resolve; 6/6 repo-path links exist; UTF-8 clean |
| `git push origin main` | `1a9107f..2dca3d1 main -> main` (accepted, fast-forward) |

## Findings not yet fixed (ranked)

1. **Note 02 "in the 11 years" (Dec 2009 → Feb 2020).** Elapsed time is 10 y 2 mo;
   11 is the calendar-year difference E2 computes (`2020 − 2009`). Defensible
   reading, not provably wrong, so left as-is — a reviewer may prefer "~10 years".
2. **Unverifiable-from-repo claims left untouched (charter rule 3 says
   traceable to public publication, which the sandbox cannot reach):** NIST IR
   8547 final 2026-10-27, EO 14412 (2026-06-22), OMB M-26-15 (2026-06-24), TLS
   1.3 federal date 2030-01-02 (note 04); "~10^4 logical qubits" in the
   Gidney–Ekerå row (note 03). All are internally consistent across notes
   01/03/04; none contradicted by anything in the repo.
3. **E2 record table is not exhaustive** (omits RSA-576, 174 d, Dec 2003 and
   RSA-640, Nov 2005 between the listed rows). The note does not claim
   exhaustiveness, so not changed; adding them would strengthen the curve.
4. **External links on the site** (`harchsecurity.tech/en/crypto-intelligence`,
   sibling repos) structurally valid but not fetch-verified (no egress).
5. **CI has no HTML lint** — only `test -s site/index.html`. An anchor/link
   check would catch future breakage cheaply.
6. **GitHub issues/PRs uninspected** — see blockers; a second pass should
   confirm the tracker is empty or triage it.

## Blockers & access limitations

- Unauthenticated GitHub API rate-limited from this sandbox (shared egress IP);
  `gh` CLI absent and no GitHub MCP tool available → open issues/PRs not
  checked this session.
- No general network egress for verifying external publications (nist.gov,
  arXiv, harchsecurity.tech); verification was internal-consistency-only.
- Git credentials were preconfigured and worked; nothing about credentials was
  read, printed, or modified.

## Exact next steps (ranked)

1. Confirm GitHub tracker state (issues/PRs) once API/MCP access exists; triage
   anything found against the charter before merging.
2. Decide "11 years" vs "~10 years" wording in note 02 (finding 1) and, if
   desired, extend the record table with RSA-576/RSA-640 (finding 3) — a
   documentation-only change citing the public announcements.
3. Optionally add a link-check step to `.github/workflows/ci.yml` (finding 5).
4. Re-audit notes 03/04 against the primary sources when network access is
   available (finding 2), especially IR 8547 final dates and the EO/OMB numbers.
5. Keep `CRYPTO_LAB_STATE.md` updated at the end of each session on this repo.
