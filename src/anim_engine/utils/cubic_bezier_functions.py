import numpy as np

def bezier_derivative(t, p0, p1, p2, p3):
    return (
        3 * (1 - t)**2 * (p1 - p0)
        + 6 * (1 - t) * t * (p2 - p1)
        + 3 * t**2 * (p3 - p2)
    )
_GL_T = np.array([
    -0.9061798459,
    -0.5384693101,
     0.0,
     0.5384693101,
     0.9061798459
])

_GL_C = np.array([
    0.2369268850,
    0.4786286705,
    0.5688888889,
    0.4786286705,
    0.2369268850
])

def cubic_bezier_arc_length(p0, p1, p2, p3): 
    length = 0.0
    for t, c in zip(_GL_T, _GL_C):
        t = 0.5 * (t + 1)   # map [-1,1] → [0,1]
        d = bezier_derivative(t, p0, p1, p2, p3)
        length += c * np.linalg.norm(d)
    return 0.5 * length


def lerp(p, q, t):
    return (1 - t) * p + t * q

def split_cubic_bezier(P0, P1, P2, P3, t):
    A = lerp(P0, P1, t)
    B = lerp(P1, P2, t)
    C = lerp(P2, P3, t)

    D = lerp(A, B, t)
    E = lerp(B, C, t)

    F = lerp(D, E, t)

    left = (P0, A, D, F)
    right = (F, E, C, P3)

    return left, right