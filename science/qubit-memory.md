# What a rejected gate reveals about a one-qubit memory

A comparison of charge probabilities can miss the cost of compressing a phase program. A reference test detects this cost if we first rotate the **coefficient basis** separately for each stored classical record.

## The one-qubit law

An unknown qubit phase gate diag(1,z), with |z| = 1, is available for N ≥ 1 forward calls before the data arrive. Adaptive training is allowed. Only one qubit and unrestricted classical information may survive the delay. No other correlated quantum system is accessible later. Require the exact gate on one data qubit on acceptance, including with a reference. After recovery and discarding the program and records, the normalized rejected data channel must be within half-diamond distance δ of identity at every phase with positive rejection probability. No program return is required.

For 0 ≤ δ ≤ 1/2, the optimal worst-case success s satisfies

```math
\frac{s}{1-s}=\frac{2\sqrt{\delta(1-\delta)}}{\sin(\pi/(N+1))}.
```

The [one-qubit program and attaining instrument](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/main/science/gentle-retrieval.md) supply the sharp memory restriction and its realization. Here we derive the rejected-channel inequality that makes the restriction visible and test its effect on the smallest nontrivial example.

## The rejected-channel inequality

Use unnormalized amplitudes and the [Fourier representation](branches.md). In each refined classical training record, let the stored polynomial have coefficient Gram G. The successful environmental polynomial on data bit zero has coefficient Gram A. Exactness shifts that polynomial by one power on bit one, giving Gram B. In particular A and B have equal trace. A complete retrieval isometry, including any recovery, has rejected coefficient maps U and V for inputs zero and one. Their columns contain **all** rejected outputs including data and environment. Isometry gives

```math
U^\dagger U=G-A,\qquad V^\dagger V=G-B.
```

Allow arbitrary memory dimension for this inequality. Write h for the phase-averaged rejection probability and D for the sum over records of half the trace norm of A−B. Integrate against the common record measure for continuous records. We claim D ≤ 2h√(δ(1−δ)).

Send half of a normalized Bell pair through the instrument. Test the rejected output and reference against that same Bell pair. For each phase the probability of rejection and passing is at least the rejection probability times 1−δ. This remains true at zero rejection. Average before normalizing. Let U₀ and V₁ denote projections onto the correct output bit with that bit stripped off. Fourier orthogonality gives the mean joint pass probability as the sum over records of one quarter of the squared Frobenius norm of U₀+V₁.

Right multiplication of both maps by the same unitary preserves this norm. Choose its columns to diagonalize A−B separately for each record. Equivalently, use the positive spectral projector and its complement as two blocks and use Frobenius norms within each block. The projectors are measurable functions of the matrices, even at degeneracy. Let u and v list the squared norms in the two blocks of the **unprojected** U and V over all records. Each list sums to h. The differences are the traces of B−A on the two spectral blocks. Thus half the sum of their absolute values is exactly D.

The triangle inequality and contraction of the output projections bound each block's pass contribution by one quarter of (√u+√v)². Set C equal to the sum of √(uv) over blocks and records. Cauchy applied to the product of the sum and difference of the two square roots gives

```math
h(1-\delta)\le\frac{h+C}{2},\qquad
D^2\le (h-C)(h+C).
```

Since C ≥ h(1−2δ) ≥ 0, the claimed bound follows. The spectral blocks were used only to evaluate a norm. No observer is given access to the unknown phase, the Fourier coefficients, or a separate guarantee for each classical record.

## Why the two constraints multiply

The [two-row reduction](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/153078b728f6196dcda35d6de2f2100e7f933979/science/result.md) makes the successful Gram rank one on every contributing record. With S the forward shift, write A = a ff† and B = a (Sf)(Sf)† for a unit vector f ending in zero. Half their trace-norm difference is a√(1−|⟨f,Sf⟩|²), at least a sin(π/(N+1)). Summing a gives the phase-averaged success 1−h. The new inequality bounds that average, and hence the worst-case probability. The sine vector attains the overlap bound. Padding both residuals on their common two-dimensional span makes their square roots commute with product proportional to the span projector. Their overlap then attains the Bell-test bound, producing exactly a sign flip with probability δ on rejection.

For N = 2 use f = (1,1,0)/√2. The two unit-trace successful Grams differ by only 1/2 in total variation of their diagonals. Half their trace-norm difference is √3/2. For δ = 1/10 the [unrestricted memory law](branches.md) allows odds 1.2. The one-qubit optimum without a damage constraint allows odds 2/√3. Their joint optimum is only 0.6/sin(π/3), about 0.692820, with success about 0.409270 and normalized rejected coherence 0.8. Either separate bound alone leaves a gap.

[Reproduce the spectral test](../verification/check_qubit_memory.py) · [Learning guide](../learning/README.md) · [Overview](../README.md)
