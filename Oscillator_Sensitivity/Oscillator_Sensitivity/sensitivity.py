"""Local elasticities and one-at-a-time changes for an underdamped spring."""
import csv
from math import pi, sqrt, log, isfinite
from pathlib import Path

BASE = dict(mass=1.0, damping=0.4, stiffness=4.0)
OUTPUTS = ("Period", "Envelope half-life")
ROOT = Path(__file__).resolve().parent


def response(mass, damping, stiffness):
    if not all(isfinite(x) and x > 0 for x in (mass, damping, stiffness)):
        raise ValueError("Use positive finite parameters")
    delta = 4*mass*stiffness - damping**2
    if delta <= 0:
        raise ValueError("The system must be underdamped")
    return 4*pi*mass/sqrt(delta), 2*mass*log(2)/damping


def analytic(mass, damping, stiffness):
    response(mass, damping, stiffness)
    a = 2*mass*stiffness/(4*mass*stiffness - damping**2)
    return {"mass": (1-a, 1), "damping": (2*a-1, -1), "stiffness": (-a, 0)}


def changes(params, key, fraction):
    """Return relative output changes after one relative input shift."""
    base = response(**params)
    shifted = response(**{**params, key: params[key]*(1+fraction)})
    return tuple(y/b-1 for y,b in zip(shifted, base))


def numerical(params, key, h=1e-5):
    plus = changes(params, key, h)
    minus = changes(params, key, -h)
    return tuple((a-b)/(2*h) for a,b in zip(plus, minus))


def main():
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(11,4.5))
    fig.subplots_adjust(left=.1, right=.98, bottom=.24, top=.74, wspace=.38)
    fig.suptitle("How a 10% change affects a damped oscillator", weight="bold", fontsize=16)
    with (ROOT/"sensitivity.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["output","baseline_seconds","input","index","numerical_index",
                         "percent_at_minus10","percent_at_plus10"])
        for i, ax in enumerate(axes):
            baseline = response(**BASE)[i]
            rows = []
            for key, values in analytic(**BASE).items():
                lo, hi = [100*changes(BASE,key,h)[i] for h in (-.1,.1)]
                rows.append((key,lo,hi))
                writer.writerow([OUTPUTS[i],baseline,key,values[i],numerical(BASE,key)[i],lo,hi])
            rows.sort(key=lambda r: abs(r[2]-r[1]),reverse=True)
            for j, (key,lo,hi) in enumerate(rows):
                for val,color,label in [(lo,"#ba501d","Input −10%"),(hi,"#00736d","Input +10%")]:
                    ax.barh(j,val,color=color,height=.55,label=label if j==0 else None)
                    if val:
                        ax.text(val+(.2 if val>0 else -.2),j,f"{val:+.2f}%",va="center",
                                ha="left" if val>0 else "right",fontsize=9)
                if lo==hi==0:
                    ax.text(.4,j,"0% for both",va="center",fontsize=9)
            ax.set_yticks(range(3),[r[0].title() for r in rows])
            ax.invert_yaxis()
            ax.axvline(0,color="#344357",lw=.8)
            ax.set_xlim(-8 if i==0 else -15,8 if i==0 else 16)
            ax.set_title(f"{OUTPUTS[i]}  ·  {baseline:.3f} s",weight="bold",pad=12)
            ax.set_xlabel("Change from baseline (%)")
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0)
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",ncol=2,frameon=False)
    for ext in ("png","pdf"):
        fig.savefig(ROOT/("tornado."+ext),dpi=300)


if __name__ == "__main__":
    main()
