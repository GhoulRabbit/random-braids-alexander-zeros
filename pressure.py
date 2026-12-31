"""Integer interval certificate for the local L^12 obstruction.

No external packages. Endpoints in each matrix product have a common
implicit positive denominator, recorded in the text of the paper.
"""
from math import isqrt

D = 10**8
Q = 10**6
L = 8
U = 2360679
V = 10**7
assert (2 * V + U) ** 2 < 5 * V**2  # U/V < sqrt(5)-2


def multiply(a, b):
    x, y = a
    z, w = b
    p = x*z, x*w, y*z, y*w
    return min(p), max(p)


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(c, interval):
    assert c >= 0
    return c*interval[0], c*interval[1]


def product(matrix, other):
    return tuple(plus(multiply(matrix[i], other[j]),
                      multiply(matrix[i+1], other[j+2]))
                 for i in (0, 2) for j in (0, 1))


def quadratic(a, b, c, d):
    # Row (a,b) times [[50,39],[39,50]] times column (c,d).
    return plus(scale(50, plus(multiply(a, c), multiply(b, d))),
                scale(39, plus(multiply(a, d), multiply(b, c))))


def lower_twelfth(S):
    # S / D^(2L) bounds the squared Frobenius norm from above.
    target = Q**12 * D**(2*L)
    low, high = 0, Q+1
    while high - low > 1:
        h = (low + high)//2
        if h**12 * S <= target:
            low = h
        else:
            high = h
    assert low**12*S <= target < (low+1)**12*S
    return low


def certificate(left, right):
    assert left % 2 == right % 2 == 0
    c = (isqrt(3*D**2 + left**2)//2, isqrt(3*D**2 + right**2)//2 + 1)
    a = ((D+left)//2, (D+right)//2)
    b = ((left-D)//2, (right-D)//2)
    X, Y = (c, a, b, c), (c, b, a, c)
    words = [((1, 1), (0, 0), (0, 0), (1, 1))]
    for _ in range(L):
        words = [product(m, w) for w in words for m in (X, Y)]
    assert len(words) == 2**L
    diagonal = other = off = (0, 0)
    for word in words:
        a, b, c, d = word
        S = sum(max(x*x, y*y) for x, y in word)
        h = lower_twelfth(S)
        diagonal = plus(diagonal, scale(h, quadratic(a, b, a, b)))
        other = plus(other, scale(h, quadratic(c, d, c, d)))
        off = plus(off, scale(h, quadratic(a, b, c, d)))
    assert diagonal == other
    denominator = D**(2*L)*Q*V**L
    diagonal_low = diagonal[0] * U**L - 50*denominator
    max_off = max(abs(x*U**L - 39*denominator) for x in off)
    return (diagonal_low - max_off)*10**6 // denominator


if __name__ == "__main__":
    start, step = 999*D//1000, D//10000
    margins = [certificate(x, x+step) for x in range(start, D, step)]
    print("r in [999/1000, 1], step 1/10000, 256 words per interval")
    print("Minimum diagonal excess over the absolute off-diagonal")
    print("Lower bounds in millionths:", *margins)
    assert min(margins) >= 100000
