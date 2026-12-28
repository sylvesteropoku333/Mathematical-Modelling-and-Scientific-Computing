# How quickly does RK4 converge?

![Measured endpoint error follows the fourth-order reference](convergence.png)

For the initial value problem $y'=-y$, $y(0)=1$, the exact solution is $e^{-t}$. This example compares the classical fourth-order Runge–Kutta approximation at time 1 with $e^{-1}$.

## Reproduce the experiment

From this directory, run these commands using Python 3.10 or later.

```sh
python -m unittest -v
python -m pip install "matplotlib>=3.6"
python study.py
```

Only the plot script needs Matplotlib. It regenerates [errors.csv](errors.csv) and the graph above. The tests cover grid endpoints, a time-dependent equation, convergence order and invalid step counts.

## Interpret the results

For $N$ steps, write $E_N=|y_N-e^{-1}|$. The estimated order is $p=\log_2(E_N/E_{2N})$. The first CSV row has no previous run for comparison. At 80 and 160 steps the errors are approximately 7.56 × 10⁻¹¹ and 4.70 × 10⁻¹², giving an order of 4.0075. The dashed line is shifted vertically to make the slopes easy to compare.

## Try a second equation

Run this example from the same folder in Python.

```python
from math import e
from rk4 import solve

# y' = t + y, y(0) = 0
points = solve(lambda t, y: t + y, 0, 0, 1, 100)
print(points[-1], "Exact endpoint", e - 2)
```

The solver uses fixed steps for scalar equations. It has no adaptive error control. Very small steps can make rounding error dominate the convergence estimate.
