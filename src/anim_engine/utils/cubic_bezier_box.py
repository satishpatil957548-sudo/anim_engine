import numpy as np

def bezier_point(t, P0, P1, P2, P3):
    return (1-t)**3*P0 + 3*(1-t)**2*t*P1 + 3*(1-t)*t**2*P2 + t**3*P3

def cubic_bezier_extrema(P0, P1, P2, P3):
    def cubic_coeffs(P0, P1, P2, P3):
        # derivative coefficients: a t^2 + b t + c
        a = -P0 + 3*P1 - 3*P2 + P3
        b = 2*(P0 - 2*P1 + P2)
        c = -P0 + P1
        return a, b, c

    def solve_quadratic(a, b, c):
        # solve a t^2 + b t + c = 0
        if np.abs(a) < 1e-8:  # linear case
            if np.abs(b) < 1e-8:
                return []
            return [-c/b]
        disc = b*b - 4*a*c
        if disc < 0:
            return []
        sqrt_disc = np.sqrt(disc)
        return [(-b + sqrt_disc)/(2*a), (-b - sqrt_disc)/(2*a)]

    extrema_t = set([0,1])
    for coords in range(2):  # 0 for x, 1 for y
        a, b, c = cubic_coeffs(P0[coords], P1[coords], P2[coords], P3[coords])
        roots = solve_quadratic(a, b, c)
        for t in roots:
            if 0 < t < 1:
                extrema_t.add(t)
    
    points = np.array([bezier_point(t, P0, P1, P2, P3) for t in extrema_t])
    min_x, min_y = points.min(axis=0)
    max_x, max_y = points.max(axis=0)
    return (min_x, min_y), (max_x, max_y)