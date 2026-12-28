# Does tree height help explain timber volume?

![Timber volume model and residuals](figure.png)

## Reproduce the analysis

Open an R console in this folder and run `source("analysis.R")`. In RStudio, open the script and choose Session → Set Working Directory → To Source File Location first. No extra packages are required. Tested with R 4.5.0.

## Data and model

Run `help("trees", package="datasets")` for the source and measurement details. These are 31 felled black cherry trees. The original Girth column measures diameter in inches. Height is in feet and timber volume in cubic feet.

We fit an ordinary least squares model with natural logarithms.

$$\log V = \beta_0 + \beta_1 \log D + \beta_2 \log H + \varepsilon$$

The nested F test compares this model with a diameter-only model under the null hypothesis that the height coefficient is zero. Standard inference assumes independent normal errors with constant variance on the log scale.

## Findings

At fixed diameter, 1% greater height corresponds to about 1.12% higher fitted geometric mean volume. The height coefficient has a 95% confidence interval of 0.698 to 1.536. The model comparison gives F(1,28) = 29.86 and p = 0.00000781. The full model explains 97.77% of sample variation in log volume.

The curve holds height at 76 feet while points include all heights. The shaded region gives pointwise 95% confidence intervals for geometric mean volume. Individual trees may fall outside it. The residual plot helps assess curvature and changing spread. This small observational sample cannot establish causality or accuracy on new populations.

## Files

- [Descriptive statistics](descriptive.csv) and [coefficients with confidence intervals](coefficients.csv)
- [Regression and F test](results.txt)
- [Vector figure](figure.pdf) and [300 dpi PNG](figure.png)

The script regenerates these outputs and checks that the single added predictor's F statistic equals its squared t statistic.
