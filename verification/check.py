"""The test constructs the charge probabilities and all conditional failure overlaps for 550 choices of batch size, budget and success fraction. Run from the repository root."""
import numpy as np
for m in range(1, 11):
    for L in range(1, 12):
        N = (L + 1) * m - 1
        for x in (0.0, 0.03, 0.4, 0.8, 1.0):
            s = x * L / (L + 1)
            h = 1 - s
            r = s / (L * m)
            p = np.full(N + 1, r)
            p[:m] += (h - s / L) / (2 * m)
            p[-m:] += (h - s / L) / (2 * m)
            q = np.array([np.r_[np.zeros(w), np.full(m * L, r), np.zeros(m - w)] for w in range(m + 1)])
            assert (p - q).min() > -1e-12
            # Compare the accepted environment directly with the shifted
            # program for a nonreal phase. Its factor is the data phase.
            z = np.exp(0.79j)
            target = np.sqrt(r) * z**np.arange(L * m)
            for weight in range(m + 1):
                accepted = np.sqrt(q[weight]) * z**np.arange(N + 1)
                shifted = accepted[weight:weight + L*m]
                assert np.max(abs(shifted - z**weight * target)) < 1e-12
            f = np.sqrt(np.maximum(p - q, 0) / h)
            delta = (1 - np.sqrt(max(0, 1 - min(1, s / (L * h)) ** 2))) / 2
            model = 1 - 2 * delta * abs(np.subtract.outer(np.arange(m + 1), np.arange(m + 1))) / m
            assert np.max(abs(f @ f.T - model)) < 1e-06
            assert np.isclose(p.sum(), 1) and np.allclose(q.sum(axis=1), s)
            assert min(np.linalg.eigvalsh(model - (1 - delta))) > -1e-10
print('550 profile and conditional-channel checks passed')
