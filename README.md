# Harch Cryptographic Intelligence — Mathematical Research Laboratory

The **research laboratory** of the Harch Cryptographic Intelligence &
Post-Quantum Readiness branch (HarchCorp). This repository exists to study
the mathematical foundations of cryptography — number theory, quantum
algorithm theory, and the standards landscape — in a strictly **separate,
non-operational** environment.

It contains **no product code, no discovery tooling and no attack
capability of any kind**. The commercial and engineering sides of the branch
live in other repositories:

| Repository | Role | Separation |
|---|---|---|
| `HarchCorp/harch-security` | Corporate website + service offer | communication only |
| `HarchCorp/harch-crypto-engine` | Discovery / risk / reporting engine | engineering, defensive |
| `HarchCorp/harch-cryptomap` | Product application | engineering, defensive |
| **`HarchCorp/harch-crypto-lab`** | **Mathematical research (this repo)** | **research, isolated** |
| `HarchCorp/harch-crypto-docs` | Ecosystem documentation | governance |

## Research program

| # | Area | Open questions we study |
|---|---|---|
| 01 | [RSA foundations](research/01-rsa-foundations.md) | What exactly does the security of RSA rest on, and what is proven vs. assumed? |
| 02 | [Integer factorization — state of the art](research/02-factorization-state-of-art.md) | How far have public factoring efforts actually gone, and what does the record curve say about key-size margins? |
| 03 | [Shor's algorithm and the quantum threat](research/03-shor-quantum-threat.md) | What does the algorithm actually require (qubits, error correction, time), and how far are today's machines? |
| 04 | [Post-quantum standards timeline](research/04-pqc-standards-timeline.md) | Which standards exist, what do they mandate, and on what schedule? |
| 05 | [Research directions](research/05-research-directions.md) | Number-theoretic foundations, quantum algorithm theory, cryptographic agility — and the questions we deliberately do not chase. |

Notes are written for an informed security audience: every date and every
claim is traceable to a public publication, and every unknown is labeled as
unknown.

## Experiments

`experiments/` holds small, self-contained, reproducible programs that
illustrate mathematical concepts (primality testing, sieves, benchmark
protocols). They run on generated data, in isolation, and have **no
capability against any real system**. See
[experiments/EXPERIMENT_PROTOCOL.md](experiments/EXPERIMENT_PROTOCOL.md).

## Charter — the four rules

The full charter is [charter/CHARTER.md](charter/CHARTER.md). In short:

1. **No attack claims.** No theoretical result is ever presented as an
   operational capability. We do not claim, imply or market the ability to
   break, stress or weaken RSA, ECC or any other mechanism.
2. **Isolated experiments.** Laboratory experiments run on data we
   generated, against systems we built. Nothing here touches third-party
   infrastructure.
3. **Public sources.** Research notes cite public publications. We do not
   speculate beyond what is published, and we label conjectures as
   conjectures.
4. **Separation from commerce.** Commercial engagements of the branch
   (Post-Quantum Readiness Review) describe defensive work on the client's
   own infrastructure, under written authorization — and never reference
   laboratory research as a capability.

## Public page

`site/index.html` is a single static page (no build step) intended for
`lab.harchsecurity.tech` — see the deployment runbook in
`harch-crypto-docs`.

## License

Proprietary — (C) HarchCorp. All rights reserved. Research notes are
published for review; reuse requires attribution.
