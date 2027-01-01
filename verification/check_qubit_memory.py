"""Test the spectral bound with complex coefficients and general output leakage."""
import numpy as np


def near(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-10, rtol=2e-10)


def matrix(rng, rows, cols):
    return rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))


def check(rng, n):
    f = np.r_[matrix(rng, n, 1)[:, 0], 0]
    f /= np.linalg.norm(f)
    g = np.roll(f, 1)
    a = np.outer(f, f.conj())
    b = np.outer(g, g.conj())
    # A random common upper bound supported on the two coefficient directions.
    q, _ = np.linalg.qr(np.column_stack([f, g]))
    x = q @ matrix(rng, 2, 2)
    gram = a + b + x @ x.conj().T
    h = np.trace(gram).real - 1
    # Choose arbitrary residual maps into data x environment. Allow wrong bits.
    # Disjoint columns preserve orthogonality of the two data inputs.
    frame, _ = np.linalg.qr(matrix(rng, 8, 4))
    def residual(success, columns):
        root = np.linalg.cholesky(q.conj().T @ (gram - success) @ q).conj().T
        return columns @ root @ q.conj().T

    u, v = residual(a, frame[:, :2]), residual(b, frame[:, 2:])
    near(u.conj().T @ v, 0)
    near(u.conj().T @ u, gram - a)
    near(v.conj().T @ v, gram - b)
    eig, basis = np.linalg.eigh(a - b)
    d = abs(eig).sum() / 2
    assert d >= np.sin(np.pi / (n + 1)) - 1e-10
    assert d >= abs(np.diag(a - b)).sum() / 2 - 1e-10
    # Direct phase average and Parseval before and after a common basis change.
    coefficients = (u[:4] + v[4:]) / 2
    p = np.exp(2j * np.pi * np.outer(np.arange(n + 1),
                                   np.arange(2 * n + 1)) / (2 * n + 1))
    passed = np.mean(np.sum(abs(coefficients @ p)**2, axis=0))
    near(passed, np.linalg.norm(coefficients @ basis)**2)
    left, right = [np.sum(abs(r @ basis)**2, axis=0) for r in (u, v)]
    near(abs(left - right).sum() / 2, d)
    overlap = np.sqrt(left * right).sum()
    assert passed <= (h + overlap) / 2 + 1e-10
    assert d**2 + overlap**2 <= h**2 + 1e-9


if __name__ == '__main__':
    rng = np.random.default_rng(431)
    for n in range(1, 13):
        for _ in range(20):
            check(rng, n)
    # The diagonal-only comparison would allow odds of 1.2.
    a = np.array([[1, 1, 0], [1, 1, 0], [0, 0, 0]]) / 2
    b = a[::-1, ::-1]
    d = abs(np.linalg.eigvalsh(a - b)).sum() / 2
    near(abs(np.diag(a - b)).sum() / 2, .5)
    near(d, np.sqrt(3) / 2)
    odds = .6 / d
    near(odds / (1 + odds), .4092698519760594)
    print("240 spectral inequalities passed. Two-call success %.9f." % (odds / (1 + odds)))
