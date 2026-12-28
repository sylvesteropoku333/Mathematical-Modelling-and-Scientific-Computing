"""Generate an error table and a log-log convergence plot."""
import csv
from math import exp, log2
from pathlib import Path
from rk4 import solve


def main():
    import matplotlib.pyplot as plt

    folder = Path(__file__).resolve().parent
    counts = [5, 10, 20, 40, 80, 160]
    errors = []
    with (folder / "errors.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["steps", "h", "estimate", "absolute_error", "order"])
        for n in counts:
            value = solve(lambda t, y: -y, 0, 1, 1, n)[-1][1]
            error = abs(value - exp(-1))
            order = log2(errors[-1]/error) if errors else ""
            writer.writerow([n, 1/n, value, error, order])
            errors.append(error)

    fig, ax = plt.subplots(figsize=(8, 4.8), layout="constrained")
    ax.loglog(counts, errors, "o-", color="#00796b", lw=2, label="Measured error")
    ax.loglog(counts, [4*errors[0]*(5/n)**4 for n in counts],
              "--", color="#bd541b", label="Fourth-order reference")
    ax.set_xticks(counts, labels=counts)
    ax.minorticks_off()
    ax.set(xlabel="Number of equal steps", ylabel="Absolute error at t = 1")
    ax.set_title("RK4 convergence for exponential decay", loc="left", weight="bold")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False)
    fig.savefig(folder / "convergence.png", dpi=180)


if __name__ == "__main__":
    main()
