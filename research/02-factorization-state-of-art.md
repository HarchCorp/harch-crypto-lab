# 02 — Integer factorization: state of the art

*Research note — Harch Cryptographic Intelligence laboratory.
This note surveys the published record only. We run no factorization
attempts against any key we did not generate (charter, rule 2).*

## The algorithmic timeline (published)

| Era | Algorithm | Complexity (heuristic, for n-bit integer) |
|---|---|---|
| ancient – 1970s | trial division, Fermat, Pollard rho/p−1 | exponential |
| 1982 | quadratic sieve (Pomerance, refined by many) | sub-exponential, `L_n[1/2]` |
| 1988–93 | number field sieve (Pollard; Lenstra, Lenstra, Manasse, Pollard) — GNFS | `L_n[1/3]`, the best published classical method |

The general number field sieve (GNFS) has held the record for general
composites for three decades. Progress since is engineering: better
lattice sieving, block Wiedemann linear algebra on GPU clusters, and
massive parallelization. No published classical algorithm breaks the
`L_n[1/3]` barrier for general integers.

## The public record curve

The RSA Factoring Challenge (RSA Laboratories, 1991–2007, since
deactivated; numbers remain public reference points) and its academic
successors:

| Number | Bits | Date | Effort (as published) |
|---|---|---|---|
| RSA-140 | 463 | Feb 1999 | — |
| RSA-155 (RSA-512) | 512 | Aug 1999 | ~8,000 MIPS-years |
| RSA-200 | 663 | May 2005 | — |
| RSA-768 | 768 | Dec 2009 | ~1,500 CPU-years (Kleinjung et al.) |
| RSA-250 | 829 | Feb 2020 | ≈2,700 core-years (Boudot et al., GNFS + block Wiedemann on a commodity cluster) |

Reading of the curve, stated carefully:

- 829 bits is the **published general-composite record** as of this note.
  Anything about unpublished capabilities is speculation, and we do not
  speculate.
- The record grew ~61 bits in the 11 years between RSA-768 and RSA-250 —
  consistent with engineering progress on a fixed algorithm family, not
  with an algorithmic break.
- Extrapolating that curve to 1024 bits puts it within reach of
  nation-state-scale budgets on consensus estimates — **an extrapolation,
  labeled as one**. 1024-bit RSA is rejected by standards bodies today on
  classical grounds alone.
- No published result makes 2048-bit factoring feasible classically at any
  budget, and the same extrapolation says it stays out of reach on
  classical hardware. The reason 2048-bit RSA still has a 2030/2035
  deadline is **quantum**, not classical (note 03).

## Special composites

Special number field sieve (SNFS) variants are asymptotically faster for
structured numbers (e.g. Cunningham project numbers). This is why key
generation must use **random, unstructured moduli** — a well-known
generation requirement, restated here for completeness.

## What this means for the branch

1. Key-size policy (2048 minimum, 3072 for 128-bit level) remains sound
   **classically**; undersized keys (1024 and below) are an immediate,
   classical, here-and-now finding — the engine scores them accordingly.
2. The record curve is the *public* baseline for "what is broken"; the
   laboratory's position is that planning should use the published curve
   plus the standards schedule, not speculation about unpublished
   capability.

## References (public)

- Boudot, Gaudry, Guillevic, Heninger, Thomé, Zimmermann, *Comparing the
  difficulty of factorization of RSA-250 and RSA-240*, 2020 (IACR ePrint
  2020/697) and the factorization announcement, Feb 2020.
- Kleinjung et al., *Factorization of a 768-bit RSA modulus*, CRYPTO 2010.
- Lenstra, Lenstra (eds.), *The development of the number field sieve*
  (LNM 1554), 1993.
- Cunningham project records — public factorization tables for structured
  numbers.
