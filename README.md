# 3-dimensional Tarry's problem

These working manuscripts are shared to invite thorough discussion among professional harmonic analysts. The author does not deserve any credit for uploading them. The purpose of this upload is to encourage careful examination and discussion, rather than to declare a resolution of Tarry's problem.

> I thank **[Yuda Chen](https://tucydabc.github.io/)** for sharing a proposed resolution of the continuous Tarry problem for complete Parsell–Vinogradov systems. [Corollary 1.5](https://hexagonmath.org/pdf/2612.01249v2#page=3) of Chen’s preprint [*Critical moments and the continuous Tarry problem for complete Parsell–Vinogradov systems*](https://hexagonmath.org/2612.01249v2) (Hexagon 2612.01249v2) states the sharp convergence criterion in every dimension and degree. The [preprint](https://hexagonmath.org/2612.01249v2) reports AI-assisted cross-verification and partial human understanding; its analytic arguments remain subject to mathematical review.

The manuscripts concern the continuous Tarry convergence problem for the full total-degree Parsell-Vinogradov systems in three variables. The proposed critical exponent for the 3-dimensional Tarry's problem for degree $k$ is

```math
p_{3,k}^{\rm Tar}=3+\binom{k+3}{4}.
```

Paper I considers the case $k\ge14$, with shared estimates throughout the whole project. Paper II considers the cases $2\le k\le13$. Supplement paper supplies additional materials used by papers I and II.

[Research index: Tarry's problem, Parsell–Vinogradov system, complete affine jets, and L^p integrability](RESEARCH_INDEX.md) — statements, source locations, literature, and verification status.

[![Degree-six finite-certificate check](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/actions/workflows/verify-degree6-normal.yml/badge.svg?branch=main)](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/actions/workflows/verify-degree6-normal.yml)

The badge reports the status of the degree-six finite-certificate checker on `main`. Human verification and complete Lean verification of the proposed Tarry convergence theorem remain pending.

## Higher dimensions and comparison with Chen

These two AI-assisted working notes are dated 16 December 2026.

- **[Complete affine jets in higher dimensions](notes/higher-dimensions/Tarry_Higher_Dimensions.pdf)** gives a sufficient condition for the sharp exponent in higher dimensions and treats quadratics separately. In four variables the argument covers $k=2$ and $k\ge 12$. It uses Chen’s simplex grading to estimate the volume of coefficient sets. [LaTeX](notes/higher-dimensions/Tarry_Higher_Dimensions.tex) · [Finite checks](notes/higher-dimensions/check.py)
- **[Comparison with Chen’s proof](notes/comparison/Tarry_Proof_Comparison.pdf)** identifies the simplex weight shared by the two arguments. The examples in four variables explain why Chen’s multilinear estimate covers degrees beyond the reach of the level-set bound in the first note. [LaTeX](notes/comparison/Tarry_Proof_Comparison.tex) · [Calculations](notes/comparison/compare.py)

The scripts check finite calculations only. The notes do not independently verify Chen’s proof.

## Main idea of the proof

We consider geometric decomposition of the frequency side, where the coefficients of the polynomial phase function lives in. The main ingredient is the use of complete affine jets. Given an affine transformation $T:u\mapsto c+Bu$ with $c\in\mathbb{R}^3$ and $B\in GL_3(\mathbb{R})$, the coefficient vector of $F(c+Bu)-F(c)$ is called the complete affine jet of $F$ at frame $(c,B)$. Translation in $c$ mixes homogeneous parts of $F$ of different degrees via a unitriangular transformation on $V_k$, the quotient vector space of 3-variable polynomials up to degree $k$, with respect to constants. Acting by $B$ preserves each homogeneous degree, and has determinant $(\det B)^{\frac{j}{3}\binom{j+2}{2}}$ on each degree.

For the geometric decomposition, we construct frames independently of $F$, as a dual of the derivative frame, constructed from the derivatives of the parametrizating function of the Parsell-Vinogradov manifold, up to order $k$. The data $(c,B)$ gives the distortion of the dual frames.

Unfortunately, we only obtain an overlapping decomposition, whose incidence counts are controlled via representation-theoretic and geometric arguments. These include filtered Hermite interpolation and transverse derivative coordinates.

## Manuscript and Lean formalization status

The proof has been checked through ChatGPT Work mode, but is yet to be human-verified. This records AI-assisted verification, with the outstanding work stated below. Lean formalization and verification are still in progress; completed and ongoing work is and will continue to be uploaded to the author's separate public repository, [Tarry-problem-lean-checkpoint-backup](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup). A complete Lean verification of the main theorem is not yet available.

**Paper I · 20 December 2026.** Lean checked both parts of Lemma 4.3 and Theorem 4.1 under three and five explicit published inputs, respectively. The statements agree with the posted manuscript. The [Paper I page](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-i.html#lean-20261220) describes the different proof used for Theorem 4.1. Proposition 7.1 remains open. The Gauss branch is proved under its stated inputs, but the small-curvature branch still requires a uniform construction of planar null charts (`NullFamilies`). The main theorem (Theorem 1.1) remains open in Lean. [Reports, Lean sources and audit limits](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220)

On 13 November 2026, fresh Lean builds and declaration audits passed for three complete Paper I statements: parabolic collars (I980–I993), derivative good points and curved strips (I3202–I3218), and the algebraic surface packing cutoff (I3312–I3317). The [Paper I verification page](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-i.html#lean-verification) gives exact statement and proof lines. The [public checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/main/verification-20261113-second-portfolio) includes the Lean sources and verification report.

On 13 November 2026, five complete Paper II lemmas passed fresh Lean builds and declaration audits. The [Paper II verification page](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-ii.html#lean-verification) lists the statement and proof lines. The [checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/main/verification-20261113-paper-ii-portfolio) contains the Lean sources and verification records.

| Manuscript | PDF | LaTeX source | Manuscript status | Lean status |
| --- | --- | --- | --- | --- |
| Paper I (deg >= 14) | [Read](Complete_Affine_Jets_I.pdf) | [Source](Complete_Affine_Jets_I.tex) | Awaits final revision. | [Lemma 4.3 and Theorem 4.1 checked under published inputs](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220). Proposition 7.1 and Theorem 1.1 remain open. |
| Paper II (deg <= 13) | [Read](Complete_Affine_Jets_II.pdf) | [Source](Complete_Affine_Jets_II.tex) | Awaits verification, readability enhancement, and final revision. | Five lemmas verified. Complete verification pending. |
| Supplement | [Read](Complete_Affine_Jets_Supplement.pdf) | [Source](Complete_Affine_Jets_Supplement.tex) | Awaits verification, readability enhancement, and final revision. | Complete Lean verification pending. |

On 21 November 2026, Lean 4.19.0 verified the revised cap and transverse-collar portions of Paper I, Lemmas 3.16–3.18 and Theorem 3.21, and their use in Proposition 6.4 under the stated hypotheses. The audit of 34 public declarations found only `propext`, `Classical.choice`, and `Quot.sound`. [Verification report (PDF)](verification/Paper_I_Collar_Lean_Verification.pdf) · [Lean sources and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/8bc3781e18bc13ec128e829011d42923fabcd91c/verification-20261121-collar)

The manuscripts are uploaded from their saved working versions. Paper I was revised on 21 November 2026 to specify the cap used for short projections and the flux length used for transverse-collar preparation. The PDF and LaTeX source include this revision and the four correction groups of 2 November. The Paper I files have been named `Complete_Affine_Jets_I` here to match the companion manuscripts' cross-reference filenames.

## Acknowledgement of the established lower bound

The author has recently become aware that Cheng Bi and Ruichen Sun have established a lower bound for the Tarry convergence exponent in [*L^p integrability of functions with Fourier support on High codimension manifolds*](https://arxiv.org/abs/2610.39739), arXiv:2610.39739. Their established lower bound is acknowledged here, and their formulation of the proof seems to streamline our exposition significantly. This acknowledgement supplements the literature discussion in the working manuscripts, which still awaits revision.

## Contact

email: wjhwsh1@snu.ac.kr

project website: https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/

[![DOI](https://zenodo.org/badge/1446918716.svg)](https://doi.org/10.5281/zenodo.24051459)
