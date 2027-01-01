# Failure tolerance and query budget

For N prior phase calls with N+1=(L+1)m, exact heralded service of m delayed qubits with conditional failure half-diamond damage δ≤1/2 has optimal success odds 2L√(δ(1−δ)).

```math
\frac{s}{1-s}=2L\sqrt{\delta(1-\delta)},\qquad 0\le\delta\le\tfrac12.
```

## The service contract

An unknown phase gate diag(1,z), |z|=1, is available for N forward calls before the data arrive. Adaptive training and arbitrary storage are allowed. One later parallel batch of m qubits must receive the exact tensor-power gate on success, including on reference-entangled inputs. On failure, after any recovery and discarding the program, the normalized data channel must lie within half-diamond distance δ of identity for every z with positive failure. No requirement is imposed on residual program quality.

We optimize the worst phase success s. For m=1 this covers every N≥1. More generally L≥1, N=(L+1)m−1. The endpoint δ=0 forces s=0, whereas δ=1/2 recovers 1−m/(N+1).

## Outside the exact grid

For general N≥m, the chain converse uses L=⌊N/m⌋. Discarding excess calls gives the construction with L'=⌊(N+1)/m⌋−1 when positive. The relative gap vanishes for m=o(N) and positive δ, even if δ tends to zero. Thus high success with vanishing conditional damage requires and suffices that N√δ/m diverge. The nonresonant finite optimum is open.

## What zero damage would require

If rejection must return the data exactly, the failure operation is proportional to identity. Its environment cannot carry information about the data charge. A successful retrieval transfers different amounts of charge for different inputs. The two demands are incompatible at every finite query count.

## A concrete case

Take N=11 and m=3, so L=3. At δ=0.1 the optimal odds are 1.8 and success is 9/14. Allowing δ=1/2 raises success to 3/4. Both figures refer to the joint operation on the three data qubits.

[Continue to the proof](branches.md) · [Prior work](../references/README.md) · [Finite checks](../verification/README.md)
