# Alexander zeros of random braids on any number of strands

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 31 December 2026

[Paper](https://ghoulrabbit.github.io/random-braids-alexander-zeros/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/random-braids-alexander-zeros/) · [Version 1.0](https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v1.0)

[certificate.txt](certificate.txt) · [crossing.py](crossing.py) · [identities.py](identities.py) · [identities.txt](identities.txt)

This paper proves almost sure weak convergence and the right-arc part of [Dunfield and Tiozzo’s Conjecture 1.6](https://doi.org/10.1016/j.aim.2025.110254) for the Alexander zeros of random positive three-braids. It disproves the predicted masses of both the left arc and the unit circle. Even the almost sure lower limits of the proportions of actual roots on those sets strictly exceed the predicted numbers. The convergence theorem applies to every fixed number of strands $n\ge3$ and every group-generating step law with finite first moment in word length, including negative crossings. These generalizations were raised in [Dunfield’s 2025 ICERM lecture, slides 8, 13 and 14](https://app.icerm.brown.edu/assets/532/8961/8961_5139_Dunfield_051220250900_Slides.pdf#page=14).

The previous global convergence criterion used the area assumption in Dunfield and Tiozzo’s Conjecture 8.24. The proof here controls cancellations even on the equality set of competing Lyapunov exponents. It leaves the area conjecture itself open. The exact left-arc mass, its absolute continuity and the arclength question (C3) remain open.

## 主要结论

Dunfield 与 Tiozzo 的第 1.6 号猜想中，整体弱收敛和右弧均匀分布成立。原题中左弧的质量严格大于 $(7-3\sqrt5)/12$，单位圆总质量严格大于 $(5-\sqrt5)/4$。两式对实际根比例的几乎必然下极限也成立。在左弧的每个非退化子弧上，两种方向的穿越各自产生线性多个单根。净穿越数会漏掉方向相反的根对。

令 $p=(\sqrt5-1)/2$。以 $-1$ 为圆心、半径为 $s$ 的小圆盘内，极限质量以 $p^{2\pi/s}$ 的速度衰减，精确主项带有一个关于 $2\pi/s$ 的非恒定周期因子。这个因子由两个独立的随机连分数决定，也给出最近一批零点的泊松极限。

除整体分布外，本文还确定了单位圆右弧上的局部间距和观察窗口的临界尺度。设 $d=n-1$，总步数为 $N$。当指数和漂移 $\delta\ne0$ 时，每隔 $d$ 个零点的角距乘以 $N$ 一致趋于 $2\pi d/|\delta|$。在同一条正规半弧内选取角度窗口，若步长二阶矩有限，样本内局部点列的分布依概率趋于 Haar 酉矩阵的周期特征相位分布，当且仅当窗口长度乘以 $\sqrt N$ 趋于无穷。

对任意固定股数 $n\ge3$，独立同分布的随机步只要生成整个辫群且字长一阶矩有限，闭包 Alexander 多项式的全部非零根按重数归一化后就几乎必然弱收敛。步中可有正负两种交叉。对正辫子，单位圆上 $|\arg t|<2\pi/n$ 的弧恰有 $2/n$ 的极限质量，且弧上实际零点的比例也收敛到同一值。

对三股辫，指数和漂移的绝对值等于模群商中的音节漂移时，极限支集伸至无穷远，尾概率与 $1/R$ 成正比。其余情况的支集落在紧圆环内。对原题等概率正三股辫，支集在开左弧上除 $-1$ 外的每一点附近都有内点，且在 $(-1,0)$ 内只交实轴于一点，位于 $-0.78139$ 与 $-0.78138$ 之间。

## Theorems

For a walk on $n$ strands put $d=n-1$ and let $N$ count the steps. All limiting laws below concern Alexander zeros counted with multiplicity after removing Laurent powers.

**Theorem 1.4 and Proposition 8.1.** For the uniform positive three-braid walk, write $A_L=\{t\in S^1:\operatorname{Re}t<-1/2\}$. Almost surely

$
\nu(A_L)\ge\liminf_N\nu_N(A_L)>\frac{7-3\sqrt5}{12},\qquad
\nu(S^1)\ge\liminf_N\nu_N(S^1)>\frac{5-\sqrt5}{4}.
$

A localized crossing survives random extensions and the closing condition. The maximum of its vector trajectory prevents overcounting. Corollary 10.2 gives the corresponding strict signed-count bound for three-strand walks generating the group and projecting to semigroup generators of the modular group, with finite first moment.

**Theorems 1.5 and 9.1.** With $p=(\sqrt5-1)/2$ and a positive continuous nonconstant function $\mathcal P$ of period one,

$
\nu(B(-1,s))=p^{2\pi/s}\big(\mathcal P(2\pi/s)+o(1)\big).
$

The same asymptotic holds for the mass lying exactly on the circle. The nearest distance $d_N$ satisfies $2\pi/d_N=\log N/|\log p|+O(\log\log N)$ almost surely. The limiting extreme point process on each half is Poisson along subsequences with a converging fractional logarithmic shift, and the two halves are reflected copies. The marks come from the two continued fractions adjacent to a long run in the reduced modular word.

**Theorems 1.1 and 1.2, Corollary 10.1.** Let $\delta$ be the expected exponent sum per step. The Alexander span divided by the number of steps tends almost surely to $\kappa>0$, determined by the two Laurent valuations. Write $\chi(t)$ for the sum of the positive Lyapunov exponents of the reduced Burau product per step. The limiting probability on the punctured plane is

$$
\nu=\frac{1}{2\pi\kappa}\Delta\chi,\qquad
\nu|_{\{e^{i\theta}:|\theta|<2\pi/n\}}=\frac{|\delta|}{2\pi\kappa}\,d\theta .
$$

Here $\Delta$ is the distributional Laplacian. For positive steps $\kappa=\delta$ and the support lies in a compact annulus. The paper also treats the distinct two-strand behavior.

**Theorem 1.2, local statement.** For nonzero drift, every compact subarc in $|\theta|<2\pi/n$ has a fixed neighborhood where almost surely all zeros eventually lie exactly on the unit circle. The number on each subarc of angular length $L$ differs from $|e_N|L/(2\pi)$ by at most $d$ simultaneously, where $e_N$ is the total exponent sum.

**Theorem 3.2.** A short initial product detects exponential cancellation in the characteristic determinant. A common-root argument for integer polynomials turns a family of small minors into a single proper algebraic test at a nearby parameter. [Becker and Breuillard’s uniform anti-concentration theorem](https://arxiv.org/abs/2512.15364v1) applies to this exact test. With finite step support, for each fixed regular parameter the log determinant and the largest logarithmic exterior norm differ by $O((\log N)^2)$ almost surely. The error is $O(\log N)$ at fixed algebraic regular parameters and at the two Laurent valuations.

**Theorems 5.2 and 5.3.** Suppose $\delta\ne0$. For ordered roots in compact subarcs the angular gap from index $j$ to $j+d$, multiplied by $N$, tends uniformly to $2\pi d/|\delta|$. Near a fixed regular angle, centering at the determinant phase gives a local limit formed from the eigenangles of a Haar special unitary matrix. For a single sample, average the center over a deterministic interval $I_N$ in a fixed regular compact interval on the positive or negative half of the arc. With finite second moment the resulting local law converges in probability to the periodically repeated, rescaled eigenangle process of Haar $U(d)$ exactly when $\sqrt N\,|I_N|\to\infty$. With finite first moment the sufficient direction still holds, and convergence is almost sure uniformly on windows of length at least $N^{-1/2+\eta}$ for any fixed $\eta>0$.

**Theorem 1.3 and Proposition 6.2.** For three strands let $\rho$ be the asymptotic number per step of order-three syllables in the reduced modular quotient word. Then $\kappa=\max(\rho,|\delta|)$. The support escapes every compact annulus exactly when $\rho=|\delta|$. In that case the exterior tail is $b/(\pi\kappa R)+O(R^{-2})$, with $b>0$ the limiting transition count per step specified in the paper. One explicit law has tail $1/(4\pi R)+O(R^{-2})$.

**Theorem 7.1 and Corollary 7.2.** For finite step support generating the modular quotient as a semigroup, the paper describes the support in terms of the discrete faithful locus of the projective Burau representation and the boundary where the leading term in the potential changes. For the original uniform positive walk the real intersection is exactly

$$
\{-1/r_*,-1,-r_*,1\},\qquad 0.78138<r_*<0.78139 .
$$

The support has interior, excluding a description by the unit circle and finitely many simple or rectifiable curves. A continuous map can be space-filling. Every continuous curve from a compact interval into the punctured plane whose image and reciprocal cover the off-circle support must meet the real axis at $-1$ and at least one other point.

The two curve images together would have to contain the entire closed left arc. In particular they could not meet the unit circle only at the two nontrivial cube roots of unity. Positive mass occurs off the circle where the top exponent strictly exceeds the endpoint exponents, contradicting the proposed refinement using only the Lyapunov equality locus in Section 1.17 of Dunfield and Tiozzo.

## Reproduction

Run `python crossing.py` with Python 3.10 or later and assertions enabled. Both programs use only the Python standard library. For each of two rational parameters it enumerates all 65,536 binary words of length 16, bounds the stationary average by monotone iteration and encloses the logarithms by a finite rational series. The file `certificate.txt` records the signed bounds. The stochastic and analytic results are proved in the paper. There is no Lean formalization in this version.

As a separate finite check, run `python identities.py`. This verifies the modular quotient and Laurent polynomial identities for all 21,845 signed three-braid words through length seven, and the matrix conventions in 220 generator specializations with three to ten strands. It also verifies the explicit negative crossing of the 18-letter positive word in Section 8. See [the independent test output](identities.txt).

Compile `paper.tex` twice with XeLaTeX, Times New Roman and TeX Gyre Termes Math.

## 任意股数随机辫子的 Alexander 零点

Dunfield 与 Tiozzo 第 1.6 号猜想中的几乎必然弱收敛和右弧均匀分布成立。原题中左弧质量严格大于 (7−3√5)/12，单位圆质量严格大于 (5−√5)/4。对实际根比例的几乎必然下极限，两条严格不等式也成立。靠近 −1 时，小圆盘质量具有明确的非恒定周期因子，最近一批零点满足相应的泊松极限。对任意固定股数 n ≥ 3，可允许正负交叉和具有有限字长一阶矩的任意群生成步律。正步的单位圆右弧质量恰为 2/n。三股情形给出支集紧性的充要条件和临界 1/R 尾概率。原题中支集在开左弧上除 −1 外各点附近均有内点，在 (−1,0) 内的唯一实轴交点位于 −0.78139 与 −0.78138 之间。左弧的绝对连续性留待解决。漂移非零且步长二阶矩有限时，在固定的单侧正规角区间内，样本内局部点列的分布依概率趋于 Haar 酉矩阵的周期特征相位分布，当且仅当窗口长度乘以步数的平方根趋于无穷。

## Citation

Zirun Nie. Alexander zeros of random braids on any number of strands. Preprint, version 1.0, 31 December 2026. https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v1.0

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)

```bibtex
@unpublished{Nie2026RandomBraidZeros,
  author = {Nie, Zirun},
  title = {Alexander zeros of random braids on any number of strands},
  year = {2026},
  note = {Preprint, version 1.0, 31 December 2026},
  url = {https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v1.0}
}
```
