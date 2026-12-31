# Alexander zeros of random braids on any number of strands

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 31 December 2026

[Paper](https://ghoulrabbit.github.io/random-braids-alexander-zeros/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/random-braids-alexander-zeros/) · [Version 2.0](https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v2.0) · [Version 1.0](https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v1.0)

Dunfield and Tiozzo’s weak convergence and right-arc predictions hold. Both predicted masses are strict underestimates. We prove a local arclength law on the Lyapunov equality curves, count actual zeros at the cubic endpoints, determine local dimensions at triangle group parameters and prove convergence for signed walks on any number of strands above two.

## Problem and results

Do Alexander zeros of random positive three-braids converge almost surely? Is their limiting mass on the unit circle (5−√5)/4? What is the distance from −1 to the nearest zero? What happens for more strands, negative crossings and zero exponent drift? Is the off-circle measure carried by curves with arclength densities? How do the left-arc zeros concentrate near roots of unity?

In the original uniform positive three-braid walk the limiting left-arc mass strictly exceeds (7−3√5)/12 and the circle mass strictly exceeds (5−√5)/4. Both strict bounds hold almost surely for the lower limits of actual root proportions. Every nondegenerate left subarc has linearly many simple roots of both crossing signs.

On approach to either primitive cubic root from the left arc, the one-sided density is coth(π/√3)/(8π), also for the lower and upper limits of actual root counts divided by the step count before shrinking the arc.

The two off-circle Lyapunov equality branches at each cubic endpoint have positive continuous arclength densities. Adjacent sectors have positive mass and give zero weight to every set of σ-finite length. We determine the leading disk mass down to any fixed power of the distance to the endpoint.

Every nondegenerate left subarc sufficiently near −1 admits no L¹² density. At t = −exp(±2πi/m), m ≥ 7, the planar and left-arc measures have the same exact local dimension as both signed simple root proportions. These dimensions have a full expansion in powers of 1/m² with leading term strictly between 1/2 and 11/12.

The exact total left-arc mass, absolute continuity on that entire arc and regularity of the full equality locus remain open.

With p = (√5−1)/2, the limiting mass in the disk of radius s around −1 is p^(2π/s) times a continuous positive nonconstant periodic function of 2π/s, up to relative error tending to zero. The nearest distance d satisfies 2π/d = log N / |log p| + O(log log N) almost surely. The same function determines a Poisson law for the extreme roots.

The normalized zero measures converge almost surely for every n ≥ 3 under independent identically distributed steps generating the braid group and having finite first moment in word length. The limiting potential is the sum of the positive Burau Lyapunov exponents. The span rate κ is the sum of two Laurent valuation rates.

On the arc |θ| &lt; 2π/n the density is |δ|/(2πκ), where δ is the expected exponent sum per step. Counts of roots lying exactly on each subarc have the same limit. Positive steps give total arc mass 2/n.

For nonzero drift, each compact subarc has a fixed neighborhood in which all roots eventually lie on the unit circle almost surely. The angular gap across n−1 consecutive steps in the ordered roots, multiplied by N, tends uniformly to 2π(n−1)/|δ|.

Within a regular compact angular interval on one side of zero, spatial averages in windows of length r converge in probability to the rescaled periodic eigenangle process of Haar U(n−1) exactly when r√N tends to infinity, assuming nonzero drift and a finite second moment.

For three strands κ = max(ρ, |δ|), where ρ is the order-three syllable drift in the modular quotient. The support lies in a compact annulus exactly when ρ differs from |δ|. At equality the exterior tail is asymptotic to a positive constant times 1/R.

For the original uniform positive walk the support has interior near every point of the open left arc except possibly −1. Its intersection with the real axis consists of −1/r, −1, −r and 1, with 0.78138 &lt; r &lt; 0.78139.

## 任意股数随机辫子的 Alexander 零点

Dunfield 与 Tiozzo 第 1.6 号猜想中的几乎必然弱收敛和右弧均匀分布成立。原题中左弧质量严格大于 (7−3√5)/12，单位圆质量严格大于 (5−√5)/4。对实际根比例的几乎必然下极限，两条严格不等式也成立。靠近 −1 时，小圆盘质量具有明确的非恒定周期因子，最近一批零点满足相应的泊松极限。对任意固定股数 n ≥ 3，可允许正负交叉和具有有限字长一阶矩的任意群生成步律。正步的单位圆右弧质量恰为 2/n。三股情形给出支集紧性的充要条件和临界 1/R 尾概率。原题中支集在开左弧上除 −1 外各点附近均有内点，在 (−1,0) 内的唯一实轴交点位于 −0.78139 与 −0.78138 之间。在两个非平凡三次单位根处，左弧的单侧密度均为 coth(π/√3)/(8π)，直接数弧上的实际根也得到这一密度。每个端点附近的两条 Lyapunov 等值曲线均有正的连续弧长密度，相邻扇区还含有对所有 σ 有限长度集赋零质量的正质量。足够靠近 −1 的任意左弧子段均无 L¹² 密度。三角群参数处的精确局部维数具有任意阶渐近展开。左弧整段的绝对连续性仍待解决。漂移非零且步长二阶矩有限时，在固定的单侧正规角区间内，样本内局部点列的分布依概率趋于 Haar 酉矩阵的周期特征相位分布，当且仅当窗口长度乘以步数的平方根趋于无穷。

## Problem sources and related work

- [Dunfield and Tiozzo, Conjecture 1.6 and Theorem 1.19](https://doi.org/10.1016/j.aim.2025.110254)
- [Nathan Dunfield, ICERM lecture, slides 8, 13 and 14](https://app.icerm.brown.edu/assets/532/8961/8961_5139_Dunfield_051220250900_Slides.pdf#page=14)
- [ICERM workshop Links in Dimensions 3 and 4, May 2025](https://icerm.brown.edu/program/topical_workshop/tw-25-ld34)
- [Becker and Breuillard, Theorem 1.3 and Proposition 3.3](https://arxiv.org/abs/2512.15364v1)
- [Deroin and Dujardin, Theorems 2.6 and 3.9](https://arxiv.org/abs/1011.1365)
- [Mairesse and Mathéus, Proposition 4.5 on quotient drift](https://doi.org/10.1214/105051606000000754)
- [Bezerra and Duarte, Section 7.5 on heteroclinic tangencies](https://doi.org/10.1007/s00220-023-04815-5)
- [Tanaka, Hausdorff spectrum of harmonic measure](https://arxiv.org/abs/1411.2312v2)
- [Funar and Kohno, Section 3 on Burau representations at roots of unity](https://arxiv.org/abs/0907.0568v4)

## Supplementary files

- [certificate.txt](certificate.txt)
- [crossing.py](crossing.py)
- [identities.py](identities.py)
- [identities.txt](identities.txt)
- [pressure.py](pressure.py)
- [pressure.txt](pressure.txt)

## Verification

The proofs are analytic. One exact Python program encloses the negative real crossing by testing two rational parameters and all binary words of length 16. A second verifies the identities on 21,845 signed words and 220 matrix specializations, and checks the 18-letter negative crossing example. A third verifies the interval pressure bound on ten subintervals with 256 products each. No Lean formalization is included.

## Search terms

- Dunfield Tiozzo Conjecture 1.6 limiting distribution random positive 3 braids Alexander roots
- Alexander zeros bifurcation measure random braid negative crossings more strands ICERM
- 随机辫子 Alexander 零点 分布 弱收敛
- Alexander roots random braid microscopic spacing Haar unitary spectral statistics angular window
- Dunfield Tiozzo 3 braids Conjecture 1.6 C2 left arc mass Alexander roots circle sharp bound
- Dunfield Tiozzo C3 arclength Lyapunov equality curves Alexander zeros
- Alexander zeros triangle group exact local dimension harmonic measure Burau
- 随机正三股辫 Alexander 多项式 单位圆 左弧 绝对连续性

## Citation

Zirun Nie. Alexander zeros of random braids on any number of strands. Preprint, version 2.0, 31 December 2026. https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v2.0

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)

```bibtex
@misc{Nie2026RandomBraidsAlexanderZeros,
  author = {Nie, Zirun},
  title = {{Alexander zeros of random braids on any number of strands}},
  year = {2026},
  note = {Preprint, version 2.0},
  url = {https://github.com/GhoulRabbit/random-braids-alexander-zeros/tree/v2.0}
}
```
