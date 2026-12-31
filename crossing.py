"""Enclose the real crossing of the uniform positive three-braid zero law.

Python 3.10+ with ordinary assertions. All operations use exact integers.
The output reports one upper and one lower bound, rounded towards zero.
"""

S = 10**15
A_LO, A_HI = 618033988749894, 618033988749895
B_LO, B_HI = S - A_HI, S - A_LO
TERMS = 24
END = 2 * TERMS + 1


def ceil_div(n, d):
    return (n + d - 1) // d


TAIL = ceil_div(18 * S * 2**END, 5 * END * 3**END)


def log_bounds(n, d):
    """Return lower and upper integers for S log(n/d)."""
    a, b = n - d, n + d
    assert d > 0 and 0 <= 3 * a <= 2 * b
    lo, hi = a * S // b, ceil_div(a * S, b)
    sq_lo, sq_hi = lo * lo // S, ceil_div(hi * hi, S)
    low_sum = high_sum = 0
    for j in range(1, END, 2):
        low_sum += 2 * lo // j
        high_sum += ceil_div(2 * hi, j)
        lo = lo * sq_lo // S
        hi = ceil_div(hi * sq_hi, S)
    return low_sum, high_sum + TAIL


def certificate(p, q, m, upper):
    """Enclose F(p/q) by all m-letter images of one interval endpoint."""
    sums = [0] * (m + 1)
    counts = [0] * (m + 1)

    def visit(n, d, depth, a_count):
        # The current coordinate is n/d.  xz = (pn)/(qd).
        y, z = p * n, q * d
        if depth == m:
            sums[a_count] += log_bounds(z + y, z)[int(upper)]
            counts[a_count] += 1
            return
        visit(z + y, z, depth + 1, a_count + 1)
        visit(y, z + y, depth + 1, a_count)

    # Both maps preserve order on [0, 1/(1-x)].
    if upper:
        visit(q, q - p, 0, 0)
        a, b = A_HI, B_HI
    else:
        visit(0, 1, 0, 0)
        a, b = A_LO, B_LO
    assert sum(counts) == 2**m
    total = sum(sums[i] * a**i * b**(m - i) for i in range(m + 1))
    log_inv = log_bounds(q, p)[int(not upper)]
    # 4F(x) = 2 alpha(1-alpha) E log(1+xz) - (2-alpha) log(1/x).
    num = 2 * a * b * total - (2 * S - a) * S**(m + 1) * log_inv
    den = 4 * S**(m + 3)
    scaled = (1 if num >= 0 else -1) * (10**12 * abs(num) // den)
    direction = "at most" if upper else "at least"
    print(f"x={p}/{q} m={m} F {direction} {scaled} times 10^(-12) (rounded toward zero)")
    return scaled


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    assert A_LO**2 + S * A_LO < S**2 < A_HI**2 + S * A_HI
    assert certificate(78138, 100000, 16, True) < -900000
    assert certificate(78139, 100000, 16, False) > 1400000
