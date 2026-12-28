"""Uncertain capacity in the two-product planning model."""
import csv
from pathlib import Path
from statistics import NormalDist
import numpy as np

ROOT = Path(__file__).resolve().parent
EXACT = 61 - 7**3/48
Z = NormalDist().inv_cdf(.975)


def profit(c):
    """Optimal profit after observing capacity, valid for c >= 1."""
    c = np.asarray(c, dtype=float)
    if not np.all(np.isfinite(c) & (c >= 1)):
        raise ValueError("Use finite capacity >= 1")
    return 61 - .5*np.maximum(11-c, 0)**2


def sample(n, seed=2026):
    return np.random.default_rng(seed).uniform(4, 12, size=n)


def summary(p):
    n = len(p)
    if n < 2:
        raise ValueError("At least two observations required")
    mean = np.mean(p)
    se = np.std(p, ddof=1)/np.sqrt(n)
    return n, mean, se, mean-Z*se, mean+Z*se, np.mean(p<53), np.mean(p==61)


def main():
    import matplotlib.pyplot as plt
    c = sample(100_000)
    p = profit(c)
    sizes = np.unique(np.geomspace(100,len(p),61).round().astype(int))
    rows = [summary(p[:n]) for n in sizes]
    with (ROOT/'estimates.csv').open('w',newline='') as f:
        out = csv.writer(f)
        out.writerow(['draws','mean','standard_error','lower95','upper95','below53','at61'])
        out.writerows(rows)
    print(rows[-1])
    fig, (a,b) = plt.subplots(1,2,figsize=(12,5),layout='constrained')
    teal, rust = '#006c69','#ac431b'
    x = np.linspace(4,12,401)
    a.plot(x,profit(x),color=teal,lw=3)
    a.fill_between(x,profit(x),35,where=x<=7,color='#f6dfcb')
    a.axhline(53,color=rust,ls='--')
    a.text(4.2,54,'Profit threshold = 53',color=rust)
    a.text(5.15,37,'Below target',color=rust)
    a.set(xlabel='Available capacity',ylabel='Optimal profit',ylim=(35,63))
    n,m,_,lo,hi,*_ = np.array(rows).T
    b.fill_between(n,lo,hi,color='#b6e2db',label='Pointwise 95% interval')
    b.plot(n,m,color=teal,label='Simulated mean')
    b.axhline(EXACT,color=rust,ls='--',label=f'Exact mean = {EXACT:.3f}')
    b.set(xscale='log',xlabel='Number of draws (log scale)',ylabel='Mean profit')
    b.legend(frameon=False,loc='upper right')
    for ax,title in zip((a,b),('When does profit fall below target?', 'How precise is the estimate?')):
        ax.set_title(title,loc='left',weight='bold',pad=12)
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',alpha=.2)
    for ext in ('png','pdf'):
        fig.savefig(ROOT/('capacity.'+ext),dpi=300)


if __name__ == '__main__':
    main()
