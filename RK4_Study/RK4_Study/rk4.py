"""Fixed-step classical RK4 for a scalar initial value problem."""


def solve(f, start, initial, end, steps):
    """Return (time, value) pairs including both endpoints for y' = f(t,y)."""
    if type(steps) is not int or steps < 1:
        raise ValueError("steps must be a positive integer")
    h = (end - start) / steps
    y = initial
    points = [(start, y)]
    for i in range(steps):
        t = start + i*h
        a = f(t, y)
        b = f(t + h/2, y + h*a/2)
        c = f(t + h/2, y + h*b/2)
        d = f(t + h, y + h*c)
        y += h*(a + 2*b + 2*c + d)/6
        points.append((end if i+1 == steps else start + (i+1)*h, y))
    return points
