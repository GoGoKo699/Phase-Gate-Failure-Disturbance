# How much damage can a rejected phase gate avoid?

**If a delayed gate application fails, can the data still be used?** Exact recovery after every rejection forces zero success. Allowing even a small error δ changes the answer. For m later qubits and N earlier calls with N+1=(L+1)m, the best success probability s satisfies

```math
\frac{s}{1-s}=2L\sqrt{\delta(1-\delta)},\qquad 0\le\delta\le\tfrac12.
```

The formula covers every positive N for a single later qubit. An edge-weighted charge superposition keeps the failure channel close to identity, measured in half-diamond distance even on entangled data. All training calls precede the parallel data batch. The program can be consumed.

## Read and reproduce

- [Failure tolerance and query budget](science/result.md)
- [The Fourier bound and a matched two-branch processor](science/branches.md)
- [Learning guide and 30 milestones](learning/README.md) · [Related work](references/README.md)

Run `python3 verification/check.py` using Python 3.10 or later with NumPy. The [verification guide](verification/README.md) explains the finite examples and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
