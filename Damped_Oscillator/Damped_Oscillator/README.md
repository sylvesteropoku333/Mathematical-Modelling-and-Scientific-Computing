# When a numerical solver hides damping

![Exact and simulated displacement alongside convergence curves](comparison.png)

A 1 kg mass on a spring starts at rest, displaced by 1 m. The spring constant is 4 N/m and the damping coefficient is 0.4 N s/m. How well do three explicit methods capture the decay over ten seconds?

## Model and exact solution

$$x''+0.4x'+4x=0,\qquad x(0)=1,\quad x'(0)=0.$$

Writing $v=x'$ gives $x'=v$ and $v'=-4x-0.4v$. The characteristic roots are $-0.2\pm i\omega$ with $\omega=\sqrt{3.96}$. Applying the initial conditions gives

$$x(t)=e^{-0.2t}\left(\cos(\omega t)+\frac{0.2}{\omega}\sin(\omega t)\right).$$

## Why Euler misses the decay

For each mode, the squared magnitude of the Euler amplification factor is

$$|1+h(-0.2+i\omega)|^2=1-0.4h+4h^2.$$

At a step of 0.1 seconds this equals one. The simulated oscillations persist even though the physical amplitude decays. Try 50 steps in place of 100 using the solver below to observe artificial growth.

## Reproduce the results

Open a terminal in this folder with Python 3.10 or newer.

```sh
python -m unittest -v
python -m pip install "matplotlib>=3.6"
python oscillator.py
```

The tests use only standard Python. The script recreates [the data](errors.csv), [vector figure](comparison.pdf) and PNG. To explore a coarser grid in a Python session, run

```python
from oscillator import simulate
for n in (50, 100, 200):
    states = simulate("Euler", n)
    print(n, max(abs(x) for x, v in states[n//2:]))
```

## Reading the results

The maximum error is taken across all grid points for displacement. The observed order is the base-two logarithm of the previous error divided by the current error as step size halves. The first row for each method therefore has no order estimate.

| Method | Maximum error at 100 steps (m) | Order from 800 to 1600 steps |
|---|---:|---:|
| Forward Euler | 0.85148 | 1.043 |
| Explicit midpoint | 0.02473 | 2.001 |
| Classical RK4 | 0.00004995 | 4.001 |

The comparison uses equal step counts. Euler, midpoint and RK4 require one, two and four evaluations of the system per step respectively.
