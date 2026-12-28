"""
Fourth-Order Runge-Kutta Method (RK4)
Numerical solution of an ordinary differential equation.

Model: dy/dt = -y
Initial condition: y(0) = 1
Exact solution: y(t) = exp(-t)
"""

from math import exp

for n in (10, 20, 40, 80):
    h = 1 / n
    y = 1.0

    for _ in range(n):
        k1 = -y
        k2 = -(y + h*k1/2)
        k3 = -(y + h*k2/2)
        k4 = -(y + h*k3)

        y += h*(k1 + 2*k2 + 2*k3 + k4)/6

    print(n, f"{y:.10f}", f"{abs(y - exp(-1)):.3e}")
