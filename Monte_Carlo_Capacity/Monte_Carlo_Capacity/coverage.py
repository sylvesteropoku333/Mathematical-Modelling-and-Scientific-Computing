"""Repeat the fixed-size experiment with independent random streams."""
import csv
from numpy.random import SeedSequence
from simulate import EXACT, ROOT, sample, profit, summary


def main():
    hits = 0
    seeds = SeedSequence(721).spawn(1000)
    with (ROOT/'coverage.csv').open('w', newline='') as f:
        out = csv.writer(f)
        out.writerow(['run','mean','lower95','upper95','contains_exact'])
        for i,seed in enumerate(seeds,1):
            _,mean,_,lo,hi,*_ = summary(profit(sample(100_000,seed)))
            hit = int(lo <= EXACT <= hi)
            hits += hit
            out.writerow([i,mean,lo,hi,hit])
    print(hits, 'of', len(seeds), 'intervals contain the exact mean')


if __name__ == '__main__':
    main()
