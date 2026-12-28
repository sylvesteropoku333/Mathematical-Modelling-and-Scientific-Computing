"""Compare explicit integrators for a unit-mass damped oscillator."""
from math import sin, cos, exp, sqrt, log2
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
METHODS = ("Euler", "Midpoint", "RK4")


def exact(t):
    """Position and velocity for x(0)=1, v(0)=0."""
    w = sqrt(4 - 0.2**2)
    decay = exp(-0.2*t)
    return (decay*(cos(w*t) + 0.2*sin(w*t)/w),
            -4*decay*sin(w*t)/w)


def rhs(state):
    x, v = state
    return v, -4*x - 0.4*v


def advance(y, slope, h):
    return tuple(a + h*b for a, b in zip(y, slope))


def step(y, h, method):
    k1 = rhs(y)
    if method == "Euler":
        return advance(y, k1, h)
    k2 = rhs(advance(y, k1, h/2))
    if method == "Midpoint":
        return advance(y, k2, h)
    if method != "RK4":
        raise ValueError(method)
    k3 = rhs(advance(y, k2, h/2))
    k4 = rhs(advance(y, k3, h))
    slope = [(a+2*b+2*c+d)/6 for a,b,c,d in zip(k1,k2,k3,k4)]
    return advance(y, slope, h)


def simulate(method, n):
    if not isinstance(n, int) or n < 1:
        raise ValueError("Use a positive step count")
    states = [(1., 0.)]
    for _ in range(n):
        states.append(step(states[-1], 10/n, method))
    return states


def error(states):
    return max(abs(x-exact(10*i/(len(states)-1))[0])
               for i,(x,v) in enumerate(states))


def main():
    import matplotlib.pyplot as plt
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11,4.6), layout="constrained")
    times = [i/100 for i in range(1001)]
    ax.plot(times, [exact(t)[0] for t in times], color="#192c45", label="Exact", lw=2)
    with (ROOT/"errors.csv").open("w", newline="") as stream:
        out = csv.writer(stream)
        out.writerow(["method","steps","step_size","max_position_error","observed_order"])
        for method, color, mark in zip(METHODS, ["#b54824","#007565","#7452af"], "os^"):
            sizes, errors = [], []
            for n in (100,200,400,800,1600):
                states = simulate(method,n)
                e = error(states)
                out.writerow([method,n,10/n,e,log2(errors[-1]/e) if errors else ""])
                sizes.append(n)
                errors.append(e)
                if n == 100:
                    ax.plot([i/10 for i in range(101)], [s[0] for s in states],
                            color=color, marker=mark, markevery=9, ms=4,
                            ls="--" if method=="Euler" else "none", label=method)
            bx.loglog(sizes,errors,marker=mark,color=color,label=method)
    bx.set_xticks(sizes, labels=sizes)
    bx.minorticks_off()
    bx.set_ylim(1e-12, 4)
    ax.set(xlabel="Time (s)", ylabel="Displacement (m)", ylim=(-1.15,1.6))
    bx.set(xlabel="Steps over 10 seconds", ylabel="Maximum position error (m)")
    for panel,title in zip((ax,bx),("Damping at a 0.1 s step","Accuracy as the step size halves")):
        panel.set_title(title,loc="left",weight="bold",pad=12)
        panel.grid(alpha=.2)
        panel.legend(loc="lower left" if panel is bx else "upper right", ncol=2,frameon=False,fontsize=9)
    for ext in ("png","pdf"):
        fig.savefig(ROOT/("comparison."+ext),dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
