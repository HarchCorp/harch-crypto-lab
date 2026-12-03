# 04 — Post-quantum standards: the published timeline

*Research note — Harch Cryptographic Intelligence laboratory.
A reference sheet of the dates that drive the branch's methodology. Every
entry is a public publication; nothing is projected onto other
jurisdictions.*

## The standards

| Standard | Published | What it specifies |
|---|---|---|
| FIPS 203 | 2024-08-13 | **ML-KEM** (Module-Lattice Key-Encapsulation Mechanism, from CRYSTALS-Kyber) — key establishment |
| FIPS 204 | 2024-08-13 | **ML-DSA** (Module-Lattice Digital Signature Algorithm, from CRYSTALS-Dilithium) — signatures |
| FIPS 205 | 2024-08-13 | **SLH-DSA** (Stateless Hash-Based Digital Signature Algorithm, from SPHINCS+) — signatures |
| HQC selection | 2025-03-11 | NIST selects **HQC** (code-based KEM) as an additional standard to complement ML-KEM — a family different from lattices, hedging against future cryptanalysis |
| NIST IR 8547 (final) | 2026-10-27 | **Transition schedule**: quantum-vulnerable public-key algorithms deprecated after 2030, disallowed after 2035, at any key size |

## The deadlines (US federal, from IR 8547 final)

| Date | Requirement |
|---|---|
| 2030-12-31 | Key establishment on high-value assets and high-impact systems off quantum-vulnerable algorithms |
| 2031-12-31 | Digital signatures likewise |
| 2030 (in FIPS-validated modules) | SHA-1 disallowed |
| 2030-01-02 (per the TLS profile) | TLS 1.3 required in federal use |
| 2035 | All quantum-vulnerable public-key algorithms disallowed |

Scope note, stated exactly: these are **US federal** requirements. They land
on everyone else through the supply chain — vendors, products, cloud
services and standards bodies align to them — which is why a non-federal
organization in any market inherits the schedule in practice. The branch's
public FAQ (on the corporate site) explains this chain without inventing
local equivalents.

## Reading IR 8547 correctly

Two properties of the final document that matter for planning and that the
branch's methodology encodes:

1. **"At any key size"** — the deprecation is of the *algorithm families*
   (RSA, ECC, finite-field DH) as quantum-vulnerable, not of small keys.
   The earlier draft's 112-bit framing is gone; RSA-4096 and P-256 are on
   the same schedule.
2. **Hybrid is permitted** — combined classical + ML-KEM key establishment
   (as already standardized for TLS in IETF RFC 9370-style hybrids, and as
   deployed by major browsers/clouds since 2024) satisfies the transition
   period. This is the practical pilot path, not an exception.

## What migration goes TO

| Use | Classical (being replaced) | Post-quantum destination |
|---|---|---|
| Key establishment | RSA, (EC)DHE | ML-KEM (FIPS 203), hybrid during transition; HQC later as an alternative family |
| Signatures | RSA, ECDSA, Ed25519 | ML-DSA (FIPS 204), SLH-DSA (FIPS 205) where stateless and conservative is preferred |
| Symmetric / hashing | AES, SHA-2 | unchanged at adequate sizes (AES-256, SHA-2/SHA-3) — Grover gives at most quadratic speedup |

## What this means for the branch

The engine's knowledge base maps every inventoried mechanism onto this
table: quantum-vulnerable families get the 2030/2035 deadlines, SHA-1 gets
2030, ML-KEM/ML-DSA/SLH-DSA score as destinations with zero migration
pressure. The methodology page of the product application documents the
same mapping. When the standards move, the knowledge base changes — and
that change is a reviewed pull request with the publication cited.

## References (public)

- FIPS 203/204/205 — nist.gov, published 2024-08-13.
- NIST announcement of the HQC selection — 2025-03-11.
- NIST IR 8547 (final) — csrc.nist.gov, published 2026-10-27.
- Executive Order 14412 (2026-06-22) and OMB M-26-15 (2026-06-24) — the
  federal mobilization around the transition; CISA's CBOM work under it.
