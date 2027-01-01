# Related work

The standard probabilistic storage and retrieval result already gives lossless N/(N+1) for one qubit. The erasure paper gives its parallel lossless generalization. The one-qubit program work restricts delay memory and explicitly permits arbitrary rejection. The programming-cost paper optimizes signed simulations. Here the scientific question is what becomes of live data on the rejected branch. The success shift method is inherited. The new part is a failure distortion converse for arbitrary adaptive training, with an exact full-batch channel attaining the edge bound. Requiring the program also survive is a separate restriction and was dropped to isolate recoverability of the data itself. A channel that resets the data on failure can achieve ordinary success yet has drastic conditional cost.

## Sources

- [M. Sedlák and M. Ziman, Probabilistic storage and retrieval of qubit phase gates](https://arxiv.org/abs/2008.09555)

- [M. Sedlák, A. Bisio and M. Ziman, Optimal probabilistic storage and retrieval of unitary channels](https://arxiv.org/abs/1809.04552)

- [One-Qubit-Phase-Program, limited storage](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/153078b728f6196dcda35d6de2f2100e7f933979/science/result.md)

- [Quantum-Phase-Gate-Erasure, unrestricted rejection under loss](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/c909aea3868f0cc48c4c42e07502532be3d7ba21/science/proof.md)

- [Quantum-Phase-Programming-Cost, signed simulation](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/6ab9ebe35260bb6c3fedcb5b8f0d4c44e8cd2aba/science/results.md)

## Learning source

[J. Watrous, The Theory of Quantum Information, Cambridge University Press (2018), chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

Sections 3.1–3.3 connect tests, fidelity and completely bounded trace distance. Use half the completely bounded trace norm of the difference between the normalized rejected channel and identity. The overlap in the proof is the unsquared classical fidelity of two unnormalized distributions. The charge constraints and attaining isometry are derived separately.

This comparison covers the stated models and makes no claim of exhaustive priority.

[Scientific result](../science/result.md) · [Learning guide](../learning/README.md)

## Adding a memory limit

The [one-qubit program](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/153078b728f6196dcda35d6de2f2100e7f933979/science/result.md) bounds the overlap of shifted success amplitudes. The [rejected-channel inequality](../science/qubit-memory.md) makes that overlap constrain damage even if the recovery changes data populations. This extension concerns a single later qubit. It leaves the delayed batch result under its original storage assumptions.
