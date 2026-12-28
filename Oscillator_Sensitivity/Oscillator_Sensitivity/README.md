# What controls the period and decay of a spring?

![Tornado diagrams for period and envelope half-life](tornado.png)

The baseline matches the damped oscillator example. Mass is 1 kg, damping is 0.4 N s/m and stiffness is 4 N/m. Each bar changes one input while keeping the others fixed. Read each panel against its own horizontal scale.

## Reproduce the analysis

From this folder in Python 3.10 or newer, run

```sh
python -m unittest -v
python -m pip install "matplotlib>=3.6"
python sensitivity.py
```

The tests use the standard library. The script regenerates the [results table](sensitivity.csv), [vector chart](tornado.pdf) and PNG. Edit BASE to explore other positive values, keeping every scenario underdamped.

## Model

For $m x''+c x'+kx=0$, let $D=4mk-c^2>0$. The characteristic roots are $(-c\pm i\sqrt D)/(2m)$. The angular frequency determines the period $T$. The exponential envelope falls by half after time $H$.

$$T=\frac{4\pi m}{\sqrt D},\qquad H=\frac{2m\ln 2}{c}.$$

The envelope half-life describes the decay of the oscillation amplitude. The displacement itself can cross zero earlier.

## Normalised sensitivity indices

For output $Y$ and input $p$, the index is $S_p=(p/Y)\partial Y/\partial p$. Differentiating the logarithms of the two outputs gives the following values, where $a=2mk/D$.

| Input | Period index | Half-life index |
|---|---:|---:|
| Mass | $1-a$ | 1 |
| Damping | $2a-1$ | −1 |
| Stiffness | $-a$ | 0 |

The script checks the derivatives numerically using symmetric relative perturbations of 0.00001. Each index estimates the percentage response to a small 1% input increase. The charts instead use exact recalculations at ±10%.

## Interpretation

Damping enters the period through a small correction to 4mk at this baseline. It enters half-life directly as a reciprocal. A 10% increase in damping therefore raises the period by only 0.11% while shortening half-life by 9.09%. A 10% decrease lengthens half-life by 11.11%. Stiffness changes the period without affecting the exponential decay rate.

These rankings are local. Near critical damping the period is much more sensitive. This experiment does not measure interactions between simultaneous parameter changes.
