# The Fourier bound and a matched two-branch processor

## Fourier coefficients of both branches

Purify all operations. The pre-data program is a vector polynomial $`\sum_{k=0}^N z^k v_k`$, 0≤k≤N, with p_k=‖v_k‖² summing to 1 by Parseval. Exact success forces a common success environment a(z) for every data string, multiplied by z^w on weight w. Using weights 0 and m, a has only frequencies 0 through N−m. If m exceeds N the common environment must vanish. Write q_k for squared norms of its coefficients, zero outside this range. Their sum S is mean success.

Apply success to a superposition of any two data strings. Exact relative coherence forces their environment vectors to coincide after the data phase is removed. At zeros of the success amplitude both vectors vanish.

The failure vectors for a basis input of weight w have squared Fourier coefficient norms $`f_w(k)=p_k-q_{k-w}`$ by orthogonality of flags and the fixed extraction isometry. Their sums are h=1−S. This calculation does not require v_k to be orthogonal.

## Testing the extremes

Group the indices 0 through N−m into residue classes modulo m. Each chain offers at most L=⌊N/m⌋ positions for q, with exactly L available in each class when N+1=(L+1)m. Coefficients may vanish at any available position. The absolute variation against the m-shift, including both boundaries, is at least twice the maximum on that chain, hence at least twice the chain mass divided by L. Summing gives TV(f_0,f_m)≥S/L using half the unnormalized ℓ¹ norm. In particular S≤L/(L+1). The root overlap Σ√(f_0 f_m)≤√(h²−(S/L)²) by Cauchy on the sum and difference of square roots.

```math
\frac{S}{L}\le\frac12\sum_k|f_0(k)-f_m(k)|,\qquad\sum_k\sqrt{f_0(k)f_m(k)}\le\sqrt{h^2-(S/L)^2}.
```

Test failure with a maximally entangled qubit over the two extreme data strings and a reference, measuring projection onto the input state. Phase averaging its unnormalized pass probability gives at most (h+Σ√(f_0 f_m))/2 by Parseval, projecting each data output onto the correct string, then Cauchy.

The imposed error requires at least h(1−δ). Rearranging gives S/h≤2L√(δ(1−δ)), also bounding worst-case odds.

## An isometry with boundary weights

Fix feasible s and write h=1−s, r=s/(Lm), b=(h−s/L)/(2m). Set q_k=r for $`0\le k\lt Lm`$ and zero otherwise. Set p_k=r for all N+1 charges, adding b to each of the first and last m positions. The program uses amplitudes $`\sqrt{p_k}\,z^k`$ on one N-qubit basis string per charge prepared before parallel queries.

Coherently on data weight w and program k, route amplitude $`\sqrt{q_{k-w}/p_k}`$ to success with label k−w and the complementary amplitude to failure with label k. Zero input weights may be completed arbitrarily and s=0 uses identity. Retain the data and erase any scratch. The flags and labels define an isometry.

Success factors into the desired data gate and a common environment.

```math
\left(\sum_x \alpha_x z^{|x|}|x\rangle\right)\otimes\left(\sum_{\ell=0}^{Lm-1}\sqrt r\,z^\ell|\ell\rangle\right).
```

The first vector is the exact target for arbitrary coefficients α. The second has squared norm s, independent of the data. Replacing scalar amplitudes by reference vectors gives the same conclusion for entangled inputs.

## The complete rejected channel

Failure coherence between weights w and u is 1−2δ′|w−u|/m with δ′=(1−√(1−(s/(Lh))²))/2. Indeed the failure distributions differ by interchanging b and b+r on |w−u| pairs of boundary positions. The failure channel is a mixture of identity with probability 1−δ′ and a random sign flip with probability δ′. Draw a threshold uniformly from 1 through m and negate data strings at or above it.

This proves half-diamond error at most δ′, and the balanced superposition of extreme strings attains equality. This decomposition describes the channel. The protocol gives no additional flag identifying an undisturbed outcome. No causal multi-slot or program-return assertion is made.

[Model and claim](result.md) · [Related work](../references/README.md) · [Reproduction guide](../verification/README.md)
