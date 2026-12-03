# Research laboratory charter

**Harch Cryptographic Intelligence — mathematical research laboratory.**
This charter governs everything in this repository and everything the
laboratory publishes. It exists to keep the branch's research honest and its
commercial claims bounded — the same four rules published on
`harchsecurity.tech/en/crypto-intelligence`, restated for the laboratory
itself.

## Rule 1 — No attack claims

The laboratory studies mathematics. It does not produce, claim, imply or
market any capability to break, stress or weaken a cryptographic mechanism.

- We do not run factorization attempts against keys we did not generate.
- We do not describe any theoretical result as an operational capability.
- We never state or imply that we have broken, weakened or "solved" RSA,
  ECC, or any post-quantum scheme. If a published result by third parties
  changes the landscape, we cite it and say what it changes — nothing more.
- Nothing in this repository may be quoted in commercial material as
  evidence of offensive capability.

## Rule 2 — Isolated experiments

- Experiments run in isolated environments, on data we generated, against
  systems we built.
- No experiment targets, probes, connects to or collects anything from
  third-party infrastructure.
- Generated artifacts stay inside `experiments/` sandboxes and are never
  committed.
- Programs in `experiments/` are educational illustrations of mathematical
  concepts (sieving, primality testing, benchmarking), selected so that they
  have no capability against real deployments.

## Rule 3 — Public sources, labeled unknowns

- Every date, figure and claim in a research note is traceable to a public
  publication (papers, standards, announcements).
- Conjectures are labeled as conjectures. Extrapolations are labeled as
  extrapolations and show their assumptions.
- When the honest answer is "unknown", the note says unknown.

## Rule 4 — Separation from commerce

- The commercial offer of the branch (Post-Quantum Readiness Review,
  delivered through Harch Security) describes defensive work on the client's
  own infrastructure, under written authorization.
- The laboratory does not endorse, certify or "scientifically guarantee"
  any commercial engagement.
- Engine and product engineering live in `harch-crypto-engine` and
  `harch-cryptomap`; this repository shares no code with them.
- Findings that could affect the product's risk methodology are proposed as
  documentation changes in `harch-crypto-docs`, reviewed like any other
  change — never smuggled in as code.

## Enforcement

- Repository maintainers reject contributions that violate this charter.
- The charter is referenced in the README of every repository of the
  ecosystem and on the public laboratory page.
- Doubt is resolved in favor of the stricter reading.
