# 01 — RSA foundations

*Research note — Harch Cryptographic Intelligence laboratory.
Audience: informed security professionals. Every claim below is a matter of
public record; conjectures are labeled as such.*

## What RSA is

RSA (Rivest, Shamir, Adleman, 1977 — MIT) is a public-key cryptosystem
whose security rests on the practical difficulty of factizing large
integers. A user publishes a modulus `n = p·q` (two large primes) and an
exponent `e`; the private key is the knowledge of `p` and `q`. Encryption
and signatures are exponentiation modulo `n`; recovering the private key
from the public key is as hard as factoring `n` — **as far as anyone has
published**.

Two distinct problems hide inside that sentence, and the distinction matters:

1. **Factoring** — given `n`, find `p` and `q`. The best published classical
   algorithms are sub-exponential (see note 02).
2. **The RSA problem** — given `c = m^e mod n`, recover `m`. It is *believed*
   to be as hard as factoring, and **equivalent to factoring for the
   purposes of all published attacks** — but a formal proof of equivalence
   is not known. This is an assumption, stated as an assumption.

## Where RSA actually sits in an estate

RSA is rarely one system; it is a dependency of many:

- **TLS certificates** — the public key in most leaf and intermediate
  certificates still in service is RSA (often 2048-bit), alongside ECDSA.
- **Key establishment** — RSA key transport in TLS ≤ 1.2 cipher suites
  (removed in TLS 1.3, which only allows (EC)DHE key agreement).
- **Signatures** — code signing, document signing, JWTs (`RS256`), S/MIME,
  certificate chains.
- **SSH** — legacy `ssh-rsa` host and user keys remain common in fleets.
- **Pinned/embedded keys** — HSMs, payment switches, vendor appliances.

This dispersion is why the branch's first deliverable is an **inventory**
(the CryptoMap engine): organizations rarely know the full list above, and
the migration deadline (note 04) applies to all of it.

## Key size over time

- RSA-1024 and below are **not** acceptable today; public factoring records
  have passed 800 bits (note 02), and 1024-bit moduli are within reach of
  well-funded adversaries by consensus estimates.
- RSA-2048 is the de facto minimum (≈112-bit classical security level);
  RSA-3072 for ≈128-bit.
- NIST SP 800-57 maps these levels; the relevant horizon for RSA at *any*
  size is now set by NIST IR 8547: quantum-vulnerable public-key algorithms
  are **deprecated after 2030 and disallowed after 2035** regardless of key
  size (note 04).

## What is proven, what is assumed

| Statement | Status |
|---|---|
| RSA encryption/signature is correct (decrypt/verify inverts encrypt/sign) | proven (elementary number theory) |
| Breaking RSA (in the standard model, with the published problem statement) requires solving the RSA problem | definition |
| The RSA problem is equivalent to factoring | **not proven** — widely believed, no published counterexample |
| Factoring is hard classically | **assumption** — sub-exponential algorithms exist (GNFS); no polynomial classical algorithm is published |
| Factoring is easy on a sufficiently large fault-tolerant quantum computer | **proven** (Shor, 1994 — note 03) |

The laboratory's position: the decisive published fact for planning is the
last row. Whatever happens in classical factoring research, the migration
schedule is set by the quantum result and the standards that responded to it
(note 04).

## References (public)

- R. Rivest, A. Shamir, L. Adleman, *A method for obtaining digital
  signatures and public-key cryptosystems*, CACM 21(2), 1978.
- PKCS#1 (RFC 8017) — the RSA specifications in current use.
- NIST SP 800-57 Part 1 — key-management and security-strength guidance.
- NIST IR 8547 (final, 2026-10-27) — transition timeline, note 04.
