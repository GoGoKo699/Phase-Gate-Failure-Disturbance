# Reproducing the finite checks

Use Python 3.10 or later with NumPy from the repository root. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

The test constructs the charge probabilities and all conditional failure overlaps for 550 choices of batch size, budget and success fraction. It verifies the accepted phase factor for each charge at a nonreal test phase, to 10⁻¹². It compares the failure kernel with the analytic expression to 10⁻⁶ and checks positivity after subtracting the identity weight. It tests the specified construction and leaves optimality to the Fourier argument.

## Example output

```text
550 profile and conditional-channel checks passed
```

The [analytical argument](../science/branches.md) supports the general statement.

[Code](check.py) · [Model](../science/result.md)

## [One qubit during storage](../science/qubit-memory.md)

Run `python3 verification/check_qubit_memory.py` with Python 3.10 or later and NumPy. Keep assertions enabled. The [spectral check](check_qubit_memory.py) samples complex success coefficients and rejection isometries that can change the data bit. It compares a direct phase average with the rotated coefficient calculation and tests both inequalities. A two-call example distinguishes the diagonal comparison from the trace norm. These finite cases test the bound. They do not prove that the instrument attains it for all phases.

```text
240 spectral inequalities passed. Two-call success 0.409269852.
```
