# 05 — Research directions

*Research note — Harch Cryptographic Intelligence laboratory.
What we study, how we work, and the questions we deliberately do not chase.*

## Standing questions

### Q1 — Foundations: how much of our security is theorem, how much is habit?

RSA's equivalence to factoring is unproven (note 01); factoring hardness is
an assumption. The laboratory maintains a map of the assumptions under each
deployed primitive and watches the published literature for movement. The
deliverable is clarity, not alarm: which assumptions have survived decades
of public cryptanalysis, and which are young.

### Q2 — The analytic record as an input to risk methodology

The public factorization record (note 02) and the published quantum
resource estimates (note 03) both have wide error bars. The laboratory
studies how to use **deadline-driven** rather than **capability-estimate
-driven** risk weighting — the engine's design choice — and periodically
stress-tests that choice against the published record. Machine estimates
move; standards schedules are contracts.

### Q3 — Number theory around the hardness assumptions

Distribution of primes, smoothness probabilities, sieve behavior on
structured vs. random composites — the classical mathematical layer under
the factoring assumption. Purely theoretical study on our own data;
educational experiments only (see `experiments/`).

### Q4 — Quantum algorithm theory, as published

We follow the peer-reviewed resource-estimate literature (surface code
overheads, arithmetic circuits, memory-time trade-offs) to understand the
uncertainty in "when" — without producing capability estimates of our own
and without any claim about specific machines.

### Q5 — Cryptographic agility as an engineering discipline

The observation the whole branch rests on: the 2030/2035 transition fails
organizationally, not mathematically, if estates cannot swap mechanisms.
The laboratory studies what "agility" has meant in published practice
(algorithm negotiation in TLS/JOSE, hybrid deployment patterns, HSM and
library abstraction layers) and feeds conclusions to the product
methodology as documentation proposals.

## Working rules

- Literature-first: a note starts from published results and cites them.
- Reproducible where computation exists: experiments are scripts in this
  repository, runnable by anyone, on generated data.
- Negative results are recorded: what we looked for and did not find is a
  finding.
- Uncertainty is quantified or the note says it cannot be.

## Questions we deliberately do not chase

Stated publicly, so the boundary is auditable:

- We do not attempt to factor keys we did not generate, and we do not run
  cryptanalysis campaigns against deployed systems (charter, rules 1–2).
- We do not publish capability estimates for specific adversarial actors;
  that is speculation dressed as analysis.
- We do not chase "RSA is broken" claims that lack peer-reviewed
  publication, and we do not make any ourselves.
- We do not treat the Riemann hypothesis or any open conjecture as settled;
  where such conjectures touch cryptographic assumptions, the note says
  "conjecture" and moves on.

## Publication policy

Research notes live in this repository under review; corrections are
commits with the source cited. Nothing here is a product claim. If a note
ever becomes relevant to the commercial offer, the path is: documentation
change proposal in `harch-crypto-docs` → review → the corporate site states
the bounded fact — never the reverse.
