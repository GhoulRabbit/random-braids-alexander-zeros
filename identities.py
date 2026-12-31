"""Finite algebraic checks for Alexander zeros of random braids.

This script checks the three-strand quotient and determinants for every
signed word of length at most seven, then checks the change of coordinates
at five specializations for each generator on three through ten strands.
Use Python 3.10+ with assertions enabled. No external packages are needed.
"""

from functools import cache


# Sparse Laurent polynomials in u.  Matrices are tuples in row-major order.
def monomial(power=0, coeff=1):
    return {power: coeff} if coeff else {}


def add(f, g, sign=1):
    h = f.copy()
    for i, coeff in g.items():
        h[i] = h.get(i, 0) + sign * coeff
        if h[i] == 0:
            del h[i]
    return h


def mul(f, g):
    h = {}
    for i, a in f.items():
        for j, b in g.items():
            h[i + j] = h.get(i + j, 0) + a * b
    return {k: v for k, v in h.items() if v}


def scale(m, power=0, coeff=1):
    return tuple({i + power: coeff * a for i, a in f.items()} for f in m)


def prod(m, n):
    return tuple(add(mul(m[i], n[j]), mul(m[i + 1], n[j + 2]))
                 for i in (0, 2) for j in (0, 1))


def det(m):
    return add(mul(m[0], m[3]), mul(m[1], m[2]), -1)


def adjugate(m):
    return m[3], add({}, m[1], -1), add({}, m[2], -1), m[0]


ONE, ZERO = monomial(), {}
I = (ONE, ZERO, ZERO, ONE)
G1 = (monomial(1), monomial(-1), ZERO, monomial(-1))
G2 = (monomial(-1), ZERO, monomial(1, -1), monomial(1))
A = (monomial(2), ONE, ZERO, ONE)
B = (monomial(2), ZERO, monomial(2), ONE)
Y = prod(G1, G2)
HALF_TWIST = prod(Y, G1)

# Order-two syllables are 0.  Order-three syllables are +/-1.
STEPS = ((G1, 1, (-1, 0)), (G2, 1, (0, -1)),
         (adjugate(G1), -1, (0, 1)), (adjugate(G2), -1, (1, 0)))


def extend(word, pair):
    reduced = list(word)
    for letter in pair:
        if not reduced or bool(reduced[-1]) != bool(letter):
            reduced.append(letter)
        elif reduced.pop() == letter and letter:
            reduced.append(-letter)
    return tuple(reduced)


@cache
def normal_form(word):
    body = list(word)
    head = I
    tail = I
    if body and body[0] == 0:
        body.pop(0)
        head = HALF_TWIST
    if body and body[-1]:
        tail = Y if body.pop() == 1 else adjugate(Y)
    m, ba = I, 0
    assert len(body) % 2 == 0
    for i in range(0, len(body), 2):
        assert body[i] and body[i + 1] == 0
        m = prod(m, A if body[i] == -1 else B)
        ba += int(i > 0 and body[i - 2] == 1 and body[i] == -1)
    assert m[3][0] == 1 and m[3].get(2, 0) == ba
    assert max(m[0]) == len(body) and m[0][len(body)] == 1
    return prod(prod(head, scale(m, -(len(body) // 2))), tail)


def check_divisibility(poly):
    # u^6 = -1 and u^4 = u^2 - 1 modulo H_3(-u^2).
    coeff = [0] * 6
    for power, value in poly.items():
        assert power % 2 == 0
        j = power % 12
        coeff[j % 6] += -value if j >= 6 else value
    assert coeff[0] == coeff[4] and coeff[2] == -coeff[4]


def visit(g, exponent, word, remaining):
    target = normal_form(word)
    assert g == target or g == scale(target, coeff=-1)
    assert det(g) == ONE
    D = det(tuple(add(i, f, -1) for i, f in zip(I, scale(g, exponent))))
    assert D == {2 * exponent - i: v for i, v in D.items()}
    check_divisibility(D)
    count, vanish = 1, int(not D)
    if remaining:
        for h, delta, pair in STEPS:
            n, z = visit(prod(g, h), exponent + delta, extend(word, pair), remaining - 1)
            count += n
            vanish += z
    return count, vanish


# Integer matrices at specializations after clearing denominators.
def mat(n, m, entry):
    return [[entry(i, j) for j in range(m)] for i in range(n)]


def transpose(m):
    return [list(row) for row in zip(*m)]


def multiply(m, n):
    columns = transpose(n)
    return [[sum(a * b for a, b in zip(row, col)) for col in columns] for row in m]


def delta(i, j):
    return int(i == j)


def generator_checks():
    cases = 0
    for n in range(3, 11):
        for t in (-3, -1, 1, 2, 5):
            d = n - 1
            V = mat(d, d, lambda i, j: (1 + t) * delta(i, j)
                    - t * delta(i - 1, j) - delta(i + 1, j))
            S = mat(d, d, lambda i, j: t**(d - i - 1) * V[i][j])
            assert S == transpose(S)
            D = mat(d, n, lambda i, j: delta(i, j) - delta(i + 1, j))
            for k in range(d):
                cases += 1
                Q = mat(d, d, lambda i, j: delta(i, j) - delta(i, k) * V[i][j])
                R = mat(d, d, lambda i, j: t * delta(i, j) - delta(i, k) * V[j][i])
                T = mat(n, n, lambda i, j: (1 - t) * delta(i, j) + t * delta(i + 1, j)
                        if i == k else delta(i - 1, j) if i == k + 1 else delta(i, j))
                assert multiply(S, Q) == multiply(transpose(Q), S)
                assert multiply(multiply(transpose(R), V), Q) == [[x * t for x in row] for row in V]
                assert multiply(D, T) == multiply(transpose(Q), D)
    return cases


def negative_crossing():
    """The explicit 18-letter example, with v = u^2 + u^(-2) - 1."""
    from fractions import Fraction
    word = "112211221122112221"
    g = I
    for letter in word:
        g = prod(g, G1 if letter == "1" else G2)
    y = adjugate(G2)
    p = prod(G1, y)
    target = p
    for _ in range(6):
        target = prod(target, y)
    assert g == prod(target, p)
    f = add(add(g[0], g[3]), {18: 1, -18: 1}, -1)
    v = {2: 1, -2: 1, 0: -1}
    coeffs = (0, -4, -19, 6, 61, 37, -21, -27, -9, -1)
    poly = {}
    for a in reversed(coeffs):
        poly = add(mul(poly, v), monomial(0, a))
    assert f == poly
    lo, hi = Fraction(57, 100), Fraction(58, 100)
    value = lambda x: sum(a * x**i for i, a in enumerate(coeffs))
    lower = sum(i * a * (lo if a >= 0 else hi)**(i - 1)
                for i, a in enumerate(coeffs) if i)
    assert value(lo) < -Fraction(3, 100) and value(hi) > Fraction(27, 100)
    assert lower > 27
    return word

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    assert prod(HALF_TWIST, HALF_TWIST) == prod(prod(Y, Y), Y) == scale(I, coeff=-1)
    count, vanish = visit(I, 0, (), 7)
    distinct = normal_form.cache_info().currsize
    assert (count, distinct, vanish) == (21845, 762, 6753)
    print("{")
    print(f"  signedWords: {count},")
    print(f"  distinctReducedWords: {distinct},")
    print(f"  zeroDeterminant: {vanish}")
    print("}")
    cases = generator_checks()
    assert cases == 220
    print(f"{{ generatorCases: {cases} }}")
    print(f"{{ negativeCrossing: {negative_crossing()} }}")
