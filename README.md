# 3-dimensional Tarry's problem

These working manuscripts are shared to invite thorough discussion among professional harmonic analysts. The author does not deserve any credit for uploading them. The purpose of this upload is to encourage careful examination and discussion, rather than to declare a resolution of Tarry's problem.

> I thank **[Yuda Chen](https://tucydabc.github.io/)** for making his proposed resolution of the problem publicly available on Hexagon. [Corollary 1.5](https://hexagonmath.org/pdf/2612.01249v2#page=3) of Chen’s preprint [*Critical moments and the continuous Tarry problem for complete Parsell–Vinogradov systems*](https://hexagonmath.org/2612.01249v2) (Hexagon 2612.01249v2) states the sharp convergence criterion in every dimension and degree. The [preprint](https://hexagonmath.org/2612.01249v2) reports AI-assisted cross-verification and partial human understanding; its analytic arguments remain subject to mathematical review.

The manuscripts concern the continuous Tarry convergence problem for the full total-degree Parsell-Vinogradov systems in three variables. The proposed critical exponent for the 3-dimensional Tarry's problem for degree $k$ is

```math
p_{3,k}^{\rm Tar}=3+\binom{k+3}{4}.
```

Paper I considers the case $k\ge14$, with shared estimates throughout the whole project. Paper II considers the cases $2\le k\le13$. Supplement paper supplies additional materials used by papers I and II.

[Research index: Tarry's problem, Parsell–Vinogradov system, complete affine jets, and L^p integrability](RESEARCH_INDEX.md) — statements, source locations, literature, and verification status.

[![Degree-six finite-certificate check](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/actions/workflows/verify-degree6-normal.yml/badge.svg?branch=main)](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/actions/workflows/verify-degree6-normal.yml)

The badge tracks only the degree-six finite-certificate checker on `main`. See the [Lean verification status](#manuscript-and-lean-formalization-status) for the scope of the proofs.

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

The [Lean repository](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup) records the AI-assisted verification through ChatGPT Work mode. Human review remains incomplete.

**Paper I · 26 December 2026.** Lean 4.19.0 checked all three parts of Proposition 7.1 under 19 published hypotheses and both parts of Theorem 1.1 under 20. For $k\ge14$, the cube integral belongs to $L^p$ for finite $p>0$ exactly when $p>\chi_k+3$. The proof includes divergence at equality and the smooth amplitude bound above the threshold. The [real-null construction](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/proof/RealNullAtlas.lean#L14) supplies the uniform charts required in the earlier reduction.

[Verification report (PDF)](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/reports/Paper_I_Incidence_and_Main_Verification_20261226.pdf) · [Lean sources and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226) · [Exact hypotheses](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/Statements.log#L164-L464) · [Statement correspondence](RESEARCH_INDEX.md#paper-i-on-26-december-2026)

The external results remain explicit assumptions. Independent comparison with the cited results, a clean rebuild of the historical dependencies and final manuscript review remain pending. The [20 December record](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-i.html#lean-20261220) explains how the checked proof of Theorem 4.1 differs from the posted proof.

On 13 November 2026, fresh Lean builds and declaration audits passed for three complete Paper I statements: parabolic collars (I980–I993), derivative good points and curved strips (I3202–I3218), and the algebraic surface packing cutoff (I3312–I3317). The [Paper I verification page](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-i.html#lean-verification) gives exact statement and proof lines. The [public checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/main/verification-20261113-second-portfolio) includes the Lean sources and verification report.

On 26 December 2026, the [Paper II and Supplement checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/830e70bb5fe1af36c0f1038e555c8927948bbe72/verification-20261226-lower) added local frame and adaptive-tail estimates, packet arguments, and degree-four and degree-nine determinant checks. The [report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/830e70bb5fe1af36c0f1038e555c8927948bbe72/verification-20261226-lower/Tarry_Paper_II_and_Supplement_Verification_20261226.pdf) separates the inputs, checked conclusions and remaining work.

**Paper II, Lemma 3.11.** A [follow-up Lean proof](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/ad4a205e4eaf323b3e477ace70fc6d3575f131b7/verification-20261226-regular) supplies the projected-volume estimate and both regular-state counts. [Lemma 3.10(ii)](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/46ffd43b3fe2c3d8b711971b8c921528f9b44763/Complete_Affine_Jets_II.tex#L491) now states $H\geq1$, already assumed at II507. The [report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad4a205e4eaf323b3e477ace70fc6d3575f131b7/verification-20261226-regular/Tarry_II_Regular_State_Verification_20261226.pdf) explains the uniform bound.

**Paper II, Propositions 3.12 and 3.13.** The [weighted estimates](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive/proof/WeightedSubincidence.lean) now use one realized jet. The [adaptive partition](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive/proof/AdaptivePartition.lean) uses a coefficient-independent catalogue and the same selection for the mass, derivative and overlap bounds. The tail application is checked in the next entry. [Report (PDF)](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive/Tarry_II_Adaptive_Verification_20261226.pdf) · [Proofs and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive).

**Cubic and planar estimates.** Lean checked the [grouped tail](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/ResolvedTail.lean) using the actual adaptive resolution, the [retained cutoff assignment](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/RetainScale.lean) and the [bounded-eccentricity count](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/OrbitBounded.lean). The [new checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh) proves the weighted bounds on the adaptive mesh and [global cubic integrability](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/proof/MeshCubic.lean) for smooth compactly supported amplitudes and p > 18, assuming real semialgebraicity and the compact Łojasiewicz inequality. The [planar volume and area estimates](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/proof/MeshCapOrbit.lean) were conditional on uniform fiber counts and the stated geometric data.

**27 December 2026.** The [cubic theorem](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/CubicMoment.lean) now includes the finite-order estimate on each fixed compact support and the unit cube for p > 18 under the same two hypotheses. Lean also proves the [rational volume lemma](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/FiberVolume.lean) and the [regular preimage bounds](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/FiberChart.lean) on every angular period. The [coupled count](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/FiberCoupled.lean) retains the geometric and published hypotheses. The actual frequency-window application, coupled overlap and lower-degree main theorem remain open. [Report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/Tarry_Cubic_Fibers_Verification_20261227.pdf) · [Checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers). [Earlier verification report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/Tarry_Cubic_Mesh_Verification_20261226.pdf). [Report (PDF)](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/Tarry_Cubic_Planar_Verification_20261226.pdf) · [Proofs and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar).

On 13 November 2026, five complete Paper II lemmas passed fresh Lean builds and declaration audits. The [Paper II verification page](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-ii.html#lean-verification) lists the statement and proof lines. The [checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/main/verification-20261113-paper-ii-portfolio) contains the Lean sources and verification records.

| Manuscript | PDF | LaTeX source | Manuscript status | Lean status |
| --- | --- | --- | --- | --- |
| Paper I (deg >= 14) | [Read](Complete_Affine_Jets_I.pdf) | [Source](Complete_Affine_Jets_I.tex) | Awaits final revision. | [Main theorem checked under 20 published hypotheses](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-i.html#lean-20261226). |
| Paper II (deg <= 13) | [Read](Complete_Affine_Jets_II.pdf) | [Source](Complete_Affine_Jets_II.tex) | Awaits verification, readability enhancement, and final revision. | [Local frame estimates, weighted estimates and adaptive partition](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/paper-ii.html#lean-progress) checked. Main theorem open. |
| Supplement | [Read](Complete_Affine_Jets_Supplement.pdf) | [Source](Complete_Affine_Jets_Supplement.tex) | Awaits verification, readability enhancement, and final revision. | [Partial packet results and degree-four and degree-nine certificates](https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/supplement.html#lean-progress). Separate degree-six finite calculation. |

On 21 November 2026, Lean 4.19.0 verified the revised cap and transverse-collar portions of Paper I, Lemmas 3.16–3.18 and Theorem 3.21, and their use in Proposition 6.4 under the stated hypotheses. The audit of 34 public declarations found only `propext`, `Classical.choice`, and `Quot.sound`. [Verification report (PDF)](verification/Paper_I_Collar_Lean_Verification.pdf) · [Lean sources and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/8bc3781e18bc13ec128e829011d42923fabcd91c/verification-20261121-collar)

The manuscripts are uploaded from their saved working versions. Paper I was revised on 21 November 2026 to specify the cap used for short projections and the flux length used for transverse-collar preparation. The PDF and LaTeX source include this revision and the four correction groups of 2 November. The Paper I files have been named `Complete_Affine_Jets_I` here to match the companion manuscripts' cross-reference filenames.

## Acknowledgement of the established lower bound

The author has recently become aware that Cheng Bi and Ruichen Sun have established a lower bound for the Tarry convergence exponent in [*L^p integrability of functions with Fourier support on High codimension manifolds*](https://arxiv.org/abs/2610.39739), arXiv:2610.39739. Their established lower bound is acknowledged here, and their formulation of the proof seems to streamline our exposition significantly. This acknowledgement supplements the literature discussion in the working manuscripts, which still awaits revision.

## Contact

email: wjhwsh1@snu.ac.kr

project website: https://jaehwoo.github.io/3-dimensional-Tarry-s-problem/

[![DOI](https://zenodo.org/badge/1446918716.svg)](https://doi.org/10.5281/zenodo.24051459)
