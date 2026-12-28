"""Continuous two-product planning with shared capacity."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent


def profit(x, y):
    return 12*x + 10*y - x*x - y*y


def exact(capacity):
    if capacity < 0:
        raise ValueError("Capacity must be nonnegative")
    used = min(capacity, 11)
    x = min(used, (used+1)/2)
    return x, used-x


def solve(capacity):
    if not np.isfinite(capacity) or capacity < 0:
        raise ValueError("Capacity must be finite and nonnegative")
    result = minimize(lambda z: -profit(*z), [0., 0.], method="SLSQP",
                      jac=lambda z: 2*z - [12, 10],
                      bounds=[(0, None)]*2,
                      constraints={"type": "ineq", "fun": lambda z: capacity-z.sum()},
                      options={"ftol": 1e-12})
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def main():
    import matplotlib.pyplot as plt
    with (ROOT/"capacity.csv").open("w", newline="") as file:
        out = csv.writer(file)
        out.writerow(["capacity","x","y","profit","unused","max_coordinate_error"])
        for cap in range(15):
            z = solve(cap)
            out.writerow([cap,*z,profit(*z),max(0,cap-z.sum()),max(abs(z-exact(cap)))])

    cap = 8
    a,b = solve(cap)
    grid = np.linspace(0,8,121)
    x,y = np.meshgrid(grid,grid)
    p = profit(x,y)
    fig = plt.figure(figsize=(12,5.6))
    left = fig.add_subplot(121,projection="3d",computed_zorder=False)
    right = fig.add_subplot(122)
    left.plot_surface(x,y,p,cmap="viridis",alpha=.76,linewidth=0)
    left.plot(grid,8-grid,profit(grid,8-grid),color="#a51e38",lw=3,zorder=4)
    left.scatter(a,b,profit(a,b),s=100,zorder=5,color="#ae1231",edgecolors="white")
    left.set(xlabel="Product A",ylabel="Product B",zlabel="Profit")
    left.view_init(29,-57)
    left.set_title("Profit across production levels",weight="bold")
    right.fill([0,8,0],[0,0,8],color="#d3f0e8")
    lines = right.contour(x,y,p,levels=[10,20,30,40,50,56.5,60],colors="#45717a")
    right.clabel(lines,fontsize=9,fmt="%g",manual=[(1,2.8),(2,2.2),(3,3.6),(5.3,5.7)])
    right.plot(grid,8-grid,color="#a51e38",lw=2)
    right.scatter(a,b,s=110,color="#ae1231",edgecolors="white",zorder=5)
    right.scatter(6,5,marker="x",color="#172944",s=65)
    right.annotate("Unconstrained (6, 5)",(6,5),(4,7.35),arrowprops={"arrowstyle":"->"})
    right.annotate("Optimum (4.5, 3.5)",(a,b),(.4,4.35),arrowprops={"arrowstyle":"->"},
                   bbox=dict(fc="white",ec="none"))
    right.text(.45,.55,zorder=10,s="Feasible region",color="#075845",weight="bold",bbox=dict(fc="#d3f0e8",ec="none"))
    right.set(xlabel="Product A",ylabel="Product B",aspect="equal",xlim=(0,8),ylim=(0,8))
    right.set_title("Capacity limit of 8 units",weight="bold",pad=14)
    for ext in ("png","pdf"):
        fig.savefig(ROOT/("production."+ext),dpi=300,bbox_inches="tight")


if __name__ == "__main__":
    main()
