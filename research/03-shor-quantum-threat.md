# 03 — Shor's algorithm and the quantum threat

*Research note — Harch Cryptographic Intelligence laboratory.
We study the published theory. We build no quantum computer, run no attack,
and make no capability claims (charter, rule 1).*

## What Shor's algorithm actually is

Shor (1994) gives a quantum algorithm for two problems:

1. **Integer factorization** — reduce factoring `n` to finding the period
   `r` of `x^a mod n` (classical reduction), then find `r` with the quantum
   Fourier transform in polynomial time.
2. **Discrete logarithm** — in finite fields and (adapted by Proos–Zalka and
   others) on elliptic curves.

Complexity: polynomial in the bit-length — `O((log n)^3)`-ish gate counts
for factoring depending on the arithmetic used. This breaks RSA, finite-field
Diffie–Hellman, DSA, and elliptic-curve cryptography (ECDSA, ECDH, Ed25519)
**on the machine the algorithm assumes**: a fault-tolerant quantum computer.

What it does **not** break: symmetric primitives and hashes, at worst
quadratically via Grover's search — the reason AES-256 and SHA-2/SHA-3
remain in the post-quantum landscape with adequate sizes.

## What the machine actually requires

The published engineering estimates for factoring RSA-2048:

| Source | Assumptions | Estimate |
|---|---|---|
| Gidney & Ekerå 2019 (Google) | surface-code fault tolerance, ~1e-3 physical error rate, 8 hours | ≈20 million physical qubits (with ~10^4 logical qubits) |
| later work (e.g. Gidney 2023-2025 refinements) | improved arithmetic/layouts | materially lower estimates (thousands-to-millions of physical qubits depending on assumptions), still fault-tolerant machines |

All published estimates share two features: **error correction at scale**
and **long coherent computation**. As of this note, no published machine
meets either at the required scale; the largest demonstrated devices are
noisy, without demonstrated fault-tolerant logical qubits at the thousands.
Any claim that "RSA is broken today" contradicts the published record; any
claim that "this will never work" is a conjecture we do not make.

## Why the threat matters before the machine exists

**Harvest now, decrypt later (HNDL).** An adversary can record
quantum-vulnerable ciphertext traffic today and decrypt it once a
sufficient machine exists. For data whose confidentiality must survive into
the 2030s–2040s, the effective exposure window started when the traffic was
first collected. This is a published, named threat model (also called
"retroactive decryption"), and it is why NIST's deadlines (note 04) are
scheduled *before* any credible machine estimate — the dates protect data,
not algorithms.

Secondary effects, each published and each an argument for early inventory:

- **Signature longevity** — documents signed with RSA/ECDSA and verified
  decades later (certificates, notarized records, firmware) lose their
  integrity guarantee once forgery becomes possible.
- **Embedded lifecycles** — HSMs, smart cards, vendor appliances with
  10-year replacement cycles must start migrating earlier than the
  deadline.

## What the laboratory does with this

- Studies the published algorithm family and resource estimates — and their
  uncertainty ranges — as an input to the branch's risk methodology
  (the HNDL weights in the engine are deadline-driven, not machine-estimate
  driven, precisely because machine estimates move).
- Watches the peer-reviewed record. When a credible peer-reviewed result
  changes a resource estimate materially, it becomes a documentation change
  proposal in `harch-crypto-docs` — never a marketing claim.

## References (public)

- P. Shor, *Algorithms for quantum computation: discrete logarithms and
  factoring*, FOCS 1994; SIAM J. Comput. 26(5), 1997.
- C. Gidney, M. Ekerå, *How to factor 2048 bit RSA integers in 8 hours
  using 20 million noisy qubits*, Quantum 5, 433, 2021 (arXiv:1905.09749).
- Proos, Zalka, *Shor's discrete logarithm quantum algorithm for elliptic
  curves*, 2003 (arXiv:quant-ph/0301141).
- NIST IR 8547 (final, 2026-10-27) — the transition schedule that responds
  to this threat model.
