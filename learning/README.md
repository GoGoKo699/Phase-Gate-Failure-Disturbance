# Learning guide to how much damage can a rejected phase gate avoid?

## Source bridge

[J. Watrous, The Theory of Quantum Information, Cambridge University Press (2018), chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

Sections 3.1–3.3 connect tests, fidelity and completely bounded trace distance. Use half the completely bounded trace norm of the difference between the normalized rejected channel and identity. The overlap in the proof is the unsquared classical fidelity of two unnormalized distributions. The charge constraints and attaining isometry are derived separately.

The first 10 questions identify the operational contract and two notions of distance. The next 20 work through a boundary obstruction and the processor that meets it.

Within each section, the question builds on the preceding entry unless a different dependency is given. The left column identifies the starting point and the right column points to the argument.

## Background

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What is learned during training? | A forward call writes one power of the unknown phase onto an excited component. [Model](../science/result.md) |
| M02 · M01 | Why does data arrival time matter? | The stored state must support an input chosen after all calls are spent. [Model](../science/result.md) |
| M03 · M02 | How can a reference reveal damage? | A joint test detects coherence losses invisible on computational basis states. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M04 · M03 | What distance controls all such tests? | Use half the completely bounded trace norm for channel error. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M05 · M04 | How is a rejected branch normalized? | Divide by failure probability before comparing the data with identity. [Model](../science/result.md) |
| M06 · M05 | Can success probability depend on the input? | Exact action on all superpositions implies one common probability per phase. [Model](../science/result.md) |
| M07 · M06 | How do two classical distributions retain coherence? | Use their square-root overlap to measure indistinguishability. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M08 · M07 | What does total variation limit? | Cauchy bounds this overlap in terms of variation and common mass. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M09 · M08 | Why compare odds rather than probability? | Accepted mass needs support from a proportional amount of rejected mass. [Model](../science/result.md) |
| M10 · M09 | Which assumption changes ordinary retrieval? | Explicitly constrain rejected data while allowing the program to disappear. [Context](../references/README.md) |

## Research argument

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M11 · M10 | What is the highest training frequency? | Expand a purified adaptive circuit and count powers of the phase. [Proof](../science/branches.md) |
| M12 · M11 | Where does Parseval enter? | Squared coefficient lengths add to phase-averaged probability without mutual orthogonality. [Proof](../science/branches.md) |
| M13 · M12 | Why is the success environment common? | Exact relative phases eliminate charge-dependent side information. [Proof](../science/branches.md) |
| M14 · M13 | What frequencies may this environment occupy? | Intersect allowed ranges for the two extreme weights. [Proof](../science/branches.md) |
| M15 · M14 | How are failure coefficients determined? | Subtract the shifted accepted masses from the same training profile. [Proof](../science/branches.md) |
| M16 · M15 | Why split by residue classes? | A shift by m becomes one step along each chain. [Proof](../science/branches.md) |
| M17 · M16 | Where does the endpoint penalty arise? | The rise from zero and return to zero cost at least twice the chain maximum. [Proof](../science/branches.md) |
| M18 · M17 | How does this limit overlap? | Convert variation into a bound on the residual coherence of extreme weights. [Proof](../science/branches.md) |
| M19 · M18 | Which input tests the device sharply? | Use a maximally entangled reference over the two extreme strings. [Proof](../science/branches.md) |
| M20 · M19 | Can a phase-dependent herald improve the guarantee? | Average unnormalized pass probabilities before comparing worst-case success. [Proof](../science/branches.md) |
| M21 · M15 | What profile saturates the chain bound? | Spread successful amplitude uniformly over the allowed shifts. [Proof](../science/branches.md) |
| M22 · M21 | Where can unused weight go? | Equal boundary padding supplies shared rejection labels. [Proof](../science/branches.md) |
| M23 · M22 | Why is the processor reversible before measuring? | Retained data and charge labels preserve orthogonality within each flag. [Proof](../science/branches.md) |
| M24 · M23 | Why can the shifted charge be discarded on success? | Show factorization into the exact data and one common vector. [Proof](../science/branches.md) |
| M25 · M24 | What happens to intermediate weights? | Count pairs of exchanged boundary probabilities for a linear coherence kernel. [Proof](../science/branches.md) |
| M26 · M25 | Which mixture reproduces that kernel? | Average sign changes over all weight thresholds. [Proof](../science/branches.md) |
| M27 · M26 | How is joint channel error certified? | Bound by convexity and saturate on an extreme-weight superposition. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| M28 · M27 | What happens when padding vanishes? | Verify the limiting kernel and normalization at maximal success. [Checks](../verification/README.md) |
| M29 · M28 | How much does a leftover query block matter? | Compare the neighboring admissible chain lengths. [Model](../science/result.md) |
| M30 · M20,M27,M29 | When can high acceptance and low damage coexist? | Relate the query-to-batch ratio to the square root of the allowed error. Compare [unrestricted memory](../science/result.md) with [one stored qubit](../science/qubit-memory.md). |

[Overview](../README.md) · [Sources](../references/README.md)

## Testing the memory restriction

Use Watrous, [§2.2 on channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), to check how an isometry fixes the two rejected Gram matrices. Return to [§3.3.3 on channel distances](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) and apply a Bell test after rejection. In the [two-call example](../science/qubit-memory.md), why does taking just the charge diagonal reduce the measured variation from √3/2 to 1/2? Compare the [spectral check](../verification/check_qubit_memory.py) with the charge bound in M18.
