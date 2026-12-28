# How should two products share limited capacity?

![Profit surface and feasible production plans](production.png)

This illustrative model assumes divisible quantities and diminishing returns. The coefficients are hypothetical. One unit of either product takes one unit of capacity.

$$\max P(x,y)=12x+10y-x^2-y^2,\qquad x,y\ge0,\quad x+y\le C.$$

## Exact solution

Completing the square gives $P=61-(x-6)^2-(y-5)^2$. The maximum without a capacity constraint is 61 at (6, 5). With less than 11 units available the best plan lies on the capacity boundary. Substituting $y=C-x$ gives derivative $2+2C-4x$. Setting it to zero and enforcing nonnegative quantities gives the following rule.

- For capacity below 1, allocate everything to A.
- From 1 to 11, allocate $(C+1)/2$ to A and $(C-1)/2$ to B.
- Above 11, produce 6 of A and 5 of B and leave the rest unused.

The Hessian is negative definite, so the maximiser is unique. At capacity 8, the optimum is (4.5, 3.5) with profit 56.5. The red curve shows fully utilised capacity. The surface includes infeasible plans to illustrate what the constraint rules out.

## Run in Python 3.10 or newer

From this folder run

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python optimise.py
```

The numerical solver uses SciPy SLSQP independently of the exact rule. Tests check feasibility and agreement within 0.000001 units across 17 capacities. The script regenerates the [integer capacity table](capacity.csv), [PDF figure](production.pdf) and PNG. Small differences near zero reflect rounding.

## Try it

Compare rows 8 and 9 in the table. Increasing capacity raises maximum profit by 2.5 units. Increasing capacity from 11 to 12 adds nothing because both products are already at their individual profit maxima.
