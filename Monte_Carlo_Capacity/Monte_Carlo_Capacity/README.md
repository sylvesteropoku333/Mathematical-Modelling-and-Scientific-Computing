# What happens when production capacity varies?

![Profit threshold and convergence of the sample mean](capacity.png)

This standalone extension of the two-product optimisation example assumes capacity is known before production is chosen. The uniform distribution and target are hypothetical. Each simulated period has independent capacity between 4 and 12, with all equal-length intervals equally likely.

## Reproduce the experiment

Run from this directory using Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python simulate.py
python coverage.py
```

The first script uses seed 2026 to regenerate [estimates](estimates.csv) and the figure in [PDF](capacity.pdf) and PNG. The second uses 1,000 child streams from seed 721 to regenerate [coverage results](coverage.csv).

## Exact benchmarks

Maximise $12x+10y-x^2-y^2$ over nonnegative quantities with $x+y\le C$. For the simulated range, let $u=\min(C,11)$. The maximiser is $x=(u+1)/2$ and $y=(u-1)/2$. Substitution gives

$$P(C)=61-\frac{1}{2}\max(11-C,0)^2.$$

Averaging over the uniform distribution gives

$$E[P]=61-\frac{1}{16}\int_4^{11}(11-c)^2\,dc=61-\frac{343}{48}=53.854166\ldots$$

Profit falls below 53 when capacity is below 7, with probability 3/8. It reaches 61 when capacity is at least 11, with probability 1/8. At mean capacity 8 the deterministic profit is 56.5. Using that single capacity overstates expected profit by about 2.65 units because extra capacity above 11 produces no further gain and the profit curve is concave.

## Why did the interval miss?

For each sample size the approximate 95% interval for mean profit is the sample mean plus or minus 1.96 sample standard errors. Each standard error equals the sample standard deviation divided by the square root of the draw count.

With 100,000 draws the mean was 53.808068. Its interval [53.762427, 53.853709] narrowly missed the exact mean. The probabilities below 53 and at 61 were 37.704% and 12.438%.

Across 1,000 independent repetitions of 100,000 draws, 944 intervals covered the exact mean. Confidence describes repeated sampling. The plotted intervals use overlapping prefixes of one run and are pointwise, so they cannot be counted as independent repetitions. These intervals measure simulation uncertainty in the mean, not the range of individual profits.
