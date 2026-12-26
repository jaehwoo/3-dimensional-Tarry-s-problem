# Research index: Tarry's problem and the Parsell–Vinogradov system

A source guide to the working manuscripts on continuous Tarry's problem in three variables: the Tarry convergence exponent, polynomial oscillatory integrals, complete affine jets, coefficient-volume determinants, and L^p integrability. Search variants: Parsell-Vinogradov system; three-dimensional Tarry problem; full total-degree polynomial phase.

These working manuscripts are offered for discussion. Human verification and final revision remain pending. Paper II and the Supplement also require further formalization and improvements to the exposition.

The [26 December 2026 update](#paper-i-on-26-december-2026) records the conditional Lean proof of Paper I, including Proposition 7.1 and Theorem 1.1. [Paper II and the Supplement](#paper-ii-and-supplement) have partial checks.

On 21 November 2026, Lean 4.19.0 verified the revised cap and transverse-collar portions of Paper I, Lemmas 3.16–3.18 and Theorem 3.21, and their use in Proposition 6.4 under the stated hypotheses. The audit of 34 public declarations found only `propext`, `Classical.choice`, and `Quot.sound`. [Verification report (PDF)](verification/Paper_I_Collar_Lean_Verification.pdf) · [Lean sources and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/8bc3781e18bc13ec128e829011d42923fabcd91c/verification-20261121-collar)

Locations checked on **7 November 2026**, against manuscript commit [3e95a6b](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/tree/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b) and Lean archive commit [6714b11](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/6714b11056f950c6f662df0f296a8e1076c6eba2). Manuscript and Lean source links below are pinned to these versions.

## 1. What is the claimed Tarry convergence exponent in three variables?

For an integer $k\ge2$, use the manuscript's coefficient space and zero-constant representative:

$$
V_k=\mathbb R[x,y,z]_{\le k}/\mathbb R,\qquad N_k=\binom{k+3}{3}-1,\qquad \chi_k=\binom{k+3}{4},
$$

$$
F(x,y,z)=\sum_{1\le|\alpha|\le k}c_\alpha(x,y,z)^\alpha,\qquad
\mathcal I_k(F)=\int_{[0,1]^3}e^{iF(x,y,z)}\,dx\,dy\,dz.
$$

Lebesgue measure is taken over **all nonconstant monomial coefficients** $c_\alpha$; the constant coefficient is quotiented out. This is the continuous integrability problem, rather than an integer-solution counting estimate. [Definitions: Paper I, lines 74–89](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L74-L89).

For every finite $p>0$, both main theorems claim

$$
\mathcal I_k\in L^p(V_k)\quad\Longleftrightarrow\quad p>\chi_k+3.
$$

| Degree range | Manuscript label and source | Verification status |
| --- | --- | --- |
| $k\ge14$ | Paper I, Theorem `root:main`, parts (i)–(ii), [lines 91–97](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L91-L97) | [Lean proof under 20 published hypotheses](#paper-i-on-26-december-2026). Human review and revision pending. |
| $2\le k\le13$ | Paper II, Theorem `root:main`, parts (i)–(ii), [lines 86–92](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_II.tex#L86-L92) | Working-manuscript claim; verification, readability enhancement, and final revision pending. |

The equivalence includes the proposed divergence at $p=\chi_k+3$. Part (ii) of each theorem separately claims that $F\mapsto\int_{\mathbb R^3}a(x)e^{iF(x)}\,dx$ belongs to $L^p(V_k)$ for $p>\chi_k+3$, for each fixed $a\in C_c^\infty(\mathbb R^3)$, with constants depending on the degree, support, and finitely many smooth seminorms. Part (ii) does not assert an equivalence for every amplitude. The formal result for Paper I is conditional. The main theorem of Paper II remains open in Lean.

## 2. How do complete affine jets control coefficient volume?

**Degree range:** fixed $k\ge2$; the determinant identity is stated in dimension $d\ge1$, and the volume estimate in dimension three.

For a fixed affine frame $T(u)=c+Bu$, $c\in\mathbb R^d$, $B\in\mathrm{GL}_d(\mathbb R)$, set $V_{d,k}=\mathbb R[x_1,\ldots,x_d]_{\le k}/\mathbb R$ and $\mathcal L_TF=[F\circ T]$. In dimension three the complete affine jet is represented by $F(c+Bu)-F(c)$; see Definition `def:complete-jet`, [lines 153–170](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L153-L170).

Paper I, Lemma `an:character` (i), [lines 178–183](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L178-L183), states

$$
|\det\mathcal L_T|=|\det B|^{\binom{k+d}{d+1}}.
$$

Thus in dimension three the exponent is $\chi_k=\binom{k+3}{4}$. Part (ii), [lines 185–189](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L185-L189), gives, for $v=|\det B|$, $K\ge1$ and fixed $M$,

$$
\operatorname{vol}\left\{F:\ |B^T\nabla F(c)|\le K,\quad
\sum_{r=2}^k\|D^rF(c)[B,\ldots,B]\|_{\mathrm{HS}}\le M\right\}
\lesssim_{k,M}K^3v^{-\chi_k}.
$$

**Status:** statement and fixed-frame conventions checked in the manuscript; no new Lean compilation or axiom audit, and no complete Lean correspondence asserted here.

## 3. What is available for regular d-chart sections and controlled factorization?

**Degree range:** $k\ge2$. Paper I, Lemma `reg:d-sections` (i), [lines 3225–3228](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L3225-L3228).

Assume a regular $d$ chart of Lemma `reg:regular-preparation`, with its augmented admissibility, bounded coefficient/physical windows and semialgebraic format, $P\ge2$, and $\sigma_{\min}(L_d)\ge P^{-C}$; $L_d$ omits the $D$ column of the augmented orbit matrix. See [setup, lines 1333–1344](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L1333-L1344) and [preparation, lines 1375–1396](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L1375-L1396). Here $d$ is a [group coordinate](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_I.tex#L435-L440).

The manuscript claims a bounded number of semialgebraic sections $s_\nu(t)$ of uniformly bounded description complexity, with $d(s_\nu(t))=t$, and a bounded list of exceptional fibers. Every assigned state factors as

$$
g=s_\nu(t)u,\qquad u\in\mathcal U_d=\{g:d(g)=0\},\qquad
\|u\|+\|u^{-1}\|\le P^C
$$

in homogeneous affine matrices.

**Related archived conditional Lean declaration:** [`PaperI.ActualSectionFactor.actual_component_section_factor`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/6714b11056f950c6f662df0f296a8e1076c6eba2/formalization/current/PaperILean/ActualSectionFactor.lean#L21-L49).

Its explicit inputs include published semialgebraic cell decomposition, path connectedness, compatible Hardt triviality, real semialgebraicity, one-variable Nash regularity, and piecewise Nash extensions. It also assumes a set $E$ specified by boundedly many polynomial sign conditions of bounded degree, the augmented-state window and singular-value bounds, an existing `ComponentSectionAtlas`, and membership in the chosen component-section region.

Under these inputs it constructs the actual relative factor $u=v^{-1}g$, where $v$ is the selected section value in the same $d$ fiber, proves $g=vu$ and $d(u)=0$, and bounds the homogeneous matrix and its actual inverse by an explicit power of $P$.

**Status:** conditional declaration inspected in archived source; not freshly compiled here. This correspondence covers the factorization step, not construction of the atlas, every assertion in part (i), or the unit-interval label count in part (ii). It is not verification of the entire lemma.

## 4. Where are the supplementary arguments and finite certificates?

The [supplement source](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_Supplement.tex) contains supporting arguments and finite certificate descriptions. Selected entry points:

| Degree / setting | Statement or data and source label | Verification status |
| --- | --- | --- |
| $k=3$, two variables | For $0<\beta<10^{-3}$, $K=R^\beta$, and sufficiently large $R$, an affine frequency decomposition with coefficient-independent frames and per-type overlap $\lesssim_\beta K^{A_{\rm ov}}$: Theorem `pl:packet-resolution` (alias `pl:decomposition`), [lines 118–147](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_Supplement.tex#L118-L147). | Supporting manuscript claim; no new proof audit. |
| $k=4$, three variables | Specified model rows give nonzero $34\times34$ sampling minors with tabulated determinant values and output exponent sums: Lemma `low:4:rr:minor_lemma`, [lines 820–853](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_Supplement.tex#L820-L853). | Finite identities stated in the supplement; not recomputed here. |
| $k=7,8$, three variables | Full-column regular sampling certificates and scale minima: section `supp:seven-eight:verification`, [lines 1367–1387](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_Supplement.tex#L1367-L1387). | Certificate description; no fresh execution. |
| $9\le k\le13$, three variables | Fixed sampling rows for 22 cases per degree; degree nine uses the lifted row sets: section `low:row-masks`, [lines 1411–1438](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_Supplement.tex#L1411-L1438). | Certificate description; no fresh execution. |

The supplement refers to accompanying `certificates/` JSON files, manifests, and verification scripts. The **7 November 2026** check found none of those files. The supplement, including its certificates, still awaits verification and final revision. [Checked manuscript repository tree](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/tree/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b).

### Degree-six fixed-graph normal determinant checker

Added on **11 November 2026**, the standalone checker reconstructs the $83\times83$ matrix in 12 weight blocks of sizes $2,4,6,9,12,16,12,9,6,4,2,1$. It compares each block determinant and the signed full determinant with the printed factorizations in $\mathbb Z[t]$ and checks $\deg g_6=35$ and $g_6(0)=-56623104$. It also compares all 33 degree and leading coefficient pairs in the unnormalized Euclidean sequence starting with $R=\prod_{j=1}^{11}f_j$ and $R'$ over $\mathbb F_{101}$.
[`certificates/verify_degree6_normal.py`](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/5adb4b9bf7c635c0e654e42daa0da3da739dcf67/certificates/verify_degree6_normal.py) · [Supplement `supp:normal-factors` and `supp:g6-factors`](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/3e95a6b26cf3ff42b8b5bbee1fc3ae73de70d24b/Complete_Affine_Jets_Supplement.tex#L1440-L1504).

From the repository root, use Python 3.9 or newer to install SymPy and run the checker.

```sh
python3 -m pip install sympy==1.14.0
python3 certificates/verify_degree6_normal.py
```

**First public CI execution (11 November 2026 UTC).** At commit `1d5516f`, the `Run checker` step succeeded with Python 3.11 and `sympy==1.14.0` and printed `PASS: degree-six fixed-graph finite certificate`. The run records exact-arithmetic checks against the script's embedded expectations. Human verification of the geometric arguments and complete Lean verification of the proposed Tarry convergence theorem remain pending. [GitHub Actions run #1](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/actions/runs/43123858368).

**Source-consistency guard (13 November 2026 UTC).** At commit `cc2c281`, the second public CI run started at 05:36 UTC and passed `Check manuscript source consistency`, `Test source consistency guard` (26 tests), and `Run checker`. The workflow's push and pull request path filters include the Supplement and Paper I LaTeX files. [Implementation commit](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/commit/cc2c28164c36429d4083d4fe07144bb156ad26ed) · [GitHub Actions run #2](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/actions/runs/43373157112).

The guard parses a restricted subset of LaTeX and structurally compares the Supplement's 11 factor polynomials, 12 block-determinant records (weight, size, and signed factorization), and 33 leading coefficients of the Euclidean sequence over $\mathbb F_{101}$ with literal constants extracted from the standalone checker's Python source. Unsupported syntax in these data blocks fails the check. [Source guard](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/certificates/check_degree6_source.py).

Separately, SHA-256 fingerprints cover the remaining Supplement text from `supp:normal-factors` to just before `supp:g7-factors`, plus Paper I's jet-index definition (`def:jet-indices`) and ordinary-row selection rule (`surf:ordinary-list`). A match indicates only that the fingerprinted text is unchanged from the `c6501c2` baseline after line-ending normalization. A mismatch requires source review before any baseline update, even for formatting-only edits. Mathematical verification of the formulas and comparison of revisions outside these regions require separate checks. [Fingerprint baseline](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/tree/c6501c2db457bffded229d3d0aa8674a37eae904).

The guard and regression tests use only the Python standard library. The tests exercise both checks on temporary copies. From the repository root, use Python 3.11 as in CI. [Regression tests](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/certificates/test_degree6_source.py).

```sh
python3.11 certificates/check_degree6_source.py
python3.11 certificates/test_degree6_source.py
```

The checker uses data built into the script. The separate JSON certificate packages and manifests cited for other degrees remain absent from the [checked repository tree](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/tree/5adb4b9bf7c635c0e654e42daa0da3da739dcf67).

## 5. Which lower bound comes from established literature?

Cheng Bi and Ruichen Sun, [*L^p integrability of functions with Fourier support on High codimension manifolds*](https://arxiv.org/abs/2610.39739v1), arXiv:2610.39739v1 (29 October 2026).

For $n,k\ge2$, their **Theorem 1.1** states that an $L^p(\mathbb R^{N_{n,k}})$ function with Fourier support on the $n$-dimensional Parsell–Vinogradov manifold must vanish when $1\le p<n+\binom{n+k}{n+1}$, where $N_{n,k}=\binom{n+k}{k}-1$. Their **Corollary 1.2** gives

$$
p^{\mathrm{Tar}}_{n,k}\ge n+\binom{n+k}{n+1}\quad(n\ge1,\ k\ge2).
$$

For $n=3$, this is the established lower bound $p^{\mathrm{Tar}}_{3,k}\ge3+\chi_k$. [Source: Theorem 1.1 and Section 1.2, Corollary 1.2](https://arxiv.org/html/2610.39739v1).

**Status:** external literature result, available as an arXiv preprint; no journal-acceptance claim or independent proof audit here. Its strict subcritical nonintegrability statement does not supply endpoint divergence. The matching upper bounds and endpoint arguments indexed above remain claims of these working manuscripts.

### Yuda Chen’s proposed resolution of the continuous Tarry problem

I thank **[Yuda Chen](https://tucydabc.github.io/)** for making his proposed resolution of the problem publicly available on Hexagon. [Corollary 1.5](https://hexagonmath.org/pdf/2612.01249v2#page=3) of Chen’s preprint [*Critical moments and the continuous Tarry problem for complete Parsell–Vinogradov systems*](https://hexagonmath.org/2612.01249v2) (Hexagon 2612.01249v2) states the sharp convergence criterion in every dimension and degree. The [preprint](https://hexagonmath.org/2612.01249v2) reports AI-assisted cross-verification and partial human understanding; its analytic arguments remain subject to mathematical review.

For $n\ge 1$ and $k\ge 2$, the critical exponent is

$$
p^{\mathrm{Tar}}_{n,k}=n+\binom{n+k}{n+1}.
$$

The cube integral belongs to $L^p$ exactly for $p>p^{\mathrm{Tar}}_{n,k}$. [Corollary 1.4](https://hexagonmath.org/pdf/2612.01249v2#page=3) also gives the weak endpoint and the leading logarithmic term of the critical moment for $k\ge 2$. The verification records below concern the three-dimensional manuscripts in this repository.

Two AI-assisted notes dated 16 December 2026 discuss the methods.

- [Complete affine jets in higher dimensions](notes/higher-dimensions/Tarry_Higher_Dimensions.pdf) gives the level-set argument under the sufficient condition $B_{d,k}<p_*$ defined on page 1 and a separate proof for quadratics. Here $d$ denotes the dimension. [Source and finite checks](notes/higher-dimensions/)
- [Comparison with Chen’s proof](notes/comparison/Tarry_Proof_Comparison.pdf) identifies the common weight in the simplex grading and compares the estimates in dimension four at degrees 11 and 4. [Source and calculations](notes/comparison/)

## 6. How should verification status be read?

The [public Lean source archive](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/6714b11056f950c6f662df0f296a8e1076c6eba2/formalization/README.md#L1-L9) describes **557 saved modules** with provenance. Publication of those sources is archival.

| Evidence | Meaning in this index |
| --- | --- |
| Manuscript statement | The stated claim and source location were checked; its proof was not thereby verified. |
| Conditional Lean theorem | A declaration has explicit hypotheses; its mathematical scope is limited to those hypotheses and its actual conclusion. |
| Historical report | A saved record of an earlier run, its assumptions, and its unresolved obligations; not a fresh check of the current sources. |
| Runnable finite checker | The degree-six checker covers the fixed-graph normal determinant calculation only. |
| Fresh compilation | The dated reports distinguish original compilations, independent rebuilds and checks using previously compiled imports. |
| Full manuscript verification | Independent human review, verification of external inputs and the lower-degree proof remain pending. |

### Paper I on 26 December 2026

The [Lean 4.19.0 checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226) constructs the [real-null charts](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/proof/RealNullAtlas.lean#L14) and combines them with the Gauss branch on the [same assignment](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/proof/JointAtlas.lean#L21). The chart formats precede the defect and precision floor. One precision works for all eligible bins.

| Public statement | Lean declaration | Checked implication |
| --- | --- | --- |
| [Proposition 7.1, I2888–2903](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/4670a42902a34d962c3eec24782714cfade1ecd3/Complete_Affine_Jets_I.tex#L2888-L2903) | [`proposition_7_1`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/proof/Proposition71.lean#L40) | Under 19 published hypotheses, parts (i)–(iii) cover fixed frames, physical low-linear families and measurable restrictions for $\chi_k+3 < p < \chi_k+3+1/16$ with $\gamma=0$. |
| [Theorem 1.1, I91–97](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/4670a42902a34d962c3eec24782714cfade1ecd3/Complete_Affine_Jets_I.tex#L91-L97) | [`paper_I_main`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/proof/PaperIMain.lean#L18) | Both parts for $k\ge14$, including divergence at the threshold. The additional input gives the [positive-half-line monomial integral limits](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/Statements.log#L456-L464). |

The [statement of Theorem 1.1](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/4670a42902a34d962c3eec24782714cfade1ecd3/Complete_Affine_Jets_I.tex#L91-L97) and [Proposition 7.1 with its proof](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/4670a42902a34d962c3eec24782714cfade1ecd3/Complete_Affine_Jets_I.tex#L2888-L2926) match the working source byte for byte. The latter passage is I3001–3039 in the [report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/reports/Paper_I_Incidence_and_Main_Verification_20261226.pdf). The [source comparison](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/status.json) distinguishes these passages from the full files, which differ elsewhere.

The [audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/closure-summary.txt) rechecked 615 reachable proof bodies. The 327 [axiom queries](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/axioms.txt) found only `propext`, `Classical.choice` and `Quot.sound`. The [20 external results](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/Statements.log#L164-L464) are theorem arguments. Their correspondence with the published results requires independent review. Four modules were rebuilt separately. A complete source rebuild of all inherited dependencies remains pending. The [source archive](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/sources/Paper_I_Lean_20261226.zip) requires the pinned imports and the 20 December parent described in the [environment record](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/evidence/environment.json).

### Paper I on 20 December 2026

The [Lean 4.19.0 record](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220) identifies the two working copies by digest. The statements below agree with the [public source](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f3ddc83007da133ed9578f56ab9643b2b6af52b3/Complete_Affine_Jets_I.tex). The working copy uses revised regular preparation and a direct proof of Theorem 4.1. The sharper costs in the individual geometric tables remain outside the scope of that proof.

| Statement in the public source | Lean declaration | Scope |
| --- | --- | --- |
| [Lemma 4.3, I1375–1396](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f3ddc83007da133ed9578f56ab9643b2b6af52b3/Complete_Affine_Jets_I.tex#L1375-L1396) | [`regularPiecesAndFixedNets`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/declarations/Lemma43.lean#L29) | Both clauses under three published real-algebraic hypotheses, in the fixed RQ presentation. |
| [Theorem 4.1, I1348–1362](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f3ddc83007da133ed9578f56ab9643b2b6af52b3/Complete_Affine_Jets_I.tex#L1348-L1362) | [`regular_tail`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/declarations/FollowRegularTail.lean#L15) | Both clauses under five published hypotheses. The counts and the fixed-label estimates use one measurable assignment. |
| [Proposition 7.1, I2888–2903](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f3ddc83007da133ed9578f56ab9643b2b6af52b3/Complete_Affine_Jets_I.tex#L2888-L2903) | [`coefficient_incidence`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/declarations/IncStatement.lean#L31) and [`physical_from_null`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/declarations/ThinTheorem.lean#L13) | At this stage parts (i) and (iii) retained the common chart input and part (ii) assumed [`NullFamilies`](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/declarations/ThinConclusion.lean#L15-L18). |
| [Theorem 1.1, I91–97](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f3ddc83007da133ed9578f56ab9643b2b6af52b3/Complete_Affine_Jets_I.tex#L91-L97) | [26 December proof](#paper-i-on-26-december-2026) | The physical incidence estimate and final assembly followed on 26 December. |

The [20 December report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/reports/Paper_I_ThinGeometry_Verification_20261220.pdf) shows where the two branches differ. For large curvature, one assignment gives both packing and the fixed-label bound in every eligible bin. For small curvature the proof gives both estimates on a supplied fiber. The [26 December construction](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a5d9bca8e103ea238aae62d7894df0b0051b2040/verification-20261226/proof/RealNullAtlas.lean#L14) supplies the planar charts uniformly for all eligible bins. The [audit record](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261220/evidence/status.json) distinguishes compilation from independent rebuilds.

### Paper I statements verified on 13 November 2026

These three complete statements passed fresh Lean 4.19 builds and the full declaration audit. The [public checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/main/verification-20261113-second-portfolio) gives the Lean sources, verification report, and retained published theorem inputs. The [26 December record](#paper-i-on-26-december-2026) gives the current scope of the main theorem.

| Result | Statement | Proof |
| --- | --- | --- |
| Parabolic collars | [I980–I993](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/Complete_Affine_Jets_I.tex#L980-L993) | [I994–I1018](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/Complete_Affine_Jets_I.tex#L994-L1018) |
| Derivative good points and curved strips | [I3202–I3218](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/Complete_Affine_Jets_I.tex#L3202-L3218) | [I3219–I3221](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/Complete_Affine_Jets_I.tex#L3219-L3221) |
| Algebraic surface packing cutoff | [I3312–I3317](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/Complete_Affine_Jets_I.tex#L3312-L3317) | [I3318–I3340](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/cc2c28164c36429d4083d4fe07144bb156ad26ed/Complete_Affine_Jets_I.tex#L3318-L3340) |

### Paper II and Supplement

The [November portfolios](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/65937da00f7e05c7be454d4480e409f38290c509/verification-20261213/portfolios) extend the five Paper II lemmas below. Lean also checked the [corridor comparison in both time directions](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/65937da00f7e05c7be454d4480e409f38290c509/verification-20261213/paper-ii/corridor) and a [local implication for Theorem 7.29(ii)](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/65937da00f7e05c7be454d4480e409f38290c509/verification-20261213/paper-ii/theorem-7.29) under geometric inputs.

**26 December 2026.** The [first checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/830e70bb5fe1af36c0f1038e555c8927948bbe72/verification-20261226-lower) contains the [verification report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/830e70bb5fe1af36c0f1038e555c8927948bbe72/verification-20261226-lower/Tarry_Paper_II_and_Supplement_Verification_20261226.pdf) and Lean sources. The [neighborhood lemma](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/46ffd43b3fe2c3d8b711971b8c921528f9b44763/Complete_Affine_Jets_II.tex#L487-L494) now states $H\ge 1$ as in II507. The [adaptive tail](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/46ffd43b3fe2c3d8b711971b8c921528f9b44763/Complete_Affine_Jets_II.tex#L648-L666) follows from the earlier minimizing-jet and resolution data.

**Lemma 3.11, both parts.** The [regular-state count](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/46ffd43b3fe2c3d8b711971b8c921528f9b44763/Complete_Affine_Jets_II.tex#L506-L525) now has a [Lean proof](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad4a205e4eaf323b3e477ace70fc6d3575f131b7/verification-20261226-regular/proof/RegularStateCount.lean). The [verification report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad4a205e4eaf323b3e477ace70fc6d3575f131b7/verification-20261226-regular/Tarry_II_Regular_State_Verification_20261226.pdf) explains the fixed side cap, separation conventions, finite rotation charts and the uniform nonsingular fiber bound used at II520. The [weighted estimates](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad4a205e4eaf323b3e477ace70fc6d3575f131b7/verification-20261226-regular/proof/WeightedRegular.lean) use this count in each bin. [Source archive and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/ad4a205e4eaf323b3e477ace70fc6d3575f131b7/verification-20261226-regular).

**Propositions 3.12 and 3.13.** The [weighted estimate](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive/proof/WeightedSubincidence.lean) now derives the coefficient-window bounds from the realized Taylor arrays. The [adaptive partition](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive/proof/AdaptivePartition.lean) uses one measurable selection for all four conclusions at II559–577. The proof uses the fixed comparison in the radius test. The [sharper relative comparison at II593](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/SharpCover.lean) holds on that same mesh. The [grouped tail at II648–665](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/ResolvedTail.lean) now follows from the partition. The [annular estimate](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/AnnularWeighted.lean) now uses the [actual mass](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/proof/MeshMass.lean) and [incidence](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/proof/MeshTwo.lean) bounds. Under the two published inputs, [II703–714](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/proof/MeshCubic.lean) gives global integrability for smooth compactly supported amplitudes and p > 18. The [combined cubic theorem](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/CubicMoment.lean) now includes the all-radii moment bound, [finite-order control](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/CubicUniform.lean) and [cube reduction at II716](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/CubicCube.lean). [27 December report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/Tarry_Cubic_Fibers_Verification_20261227.pdf). [Updated report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/Tarry_Cubic_Mesh_Verification_20261226.pdf). [Report (PDF)](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive/Tarry_II_Adaptive_Verification_20261226.pdf) · [Checkpoint and audit](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/ad31cd3c525a7a38f3b31b1a4311996dee16460a/verification-20261226-adaptive).

**II790–870 and Supplement 738–818.** The [seven 34 × 34 determinants](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DActual.lean) use the [literal sampled coefficients](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DSampleData.lean). The [linear rows](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DTranslation.lean) allow arbitrary sample translations. The [fixed-level nets](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DNetBox.lean) and [union bound](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DNetUnion.lean) retain the power m−1 on one allocation. The [cost table](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DChartCost.lean) and [band sums](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DBandSum.lean) include the small-u product band. The fixed-bin conclusion is conditional on [sample realization at the long levels](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/proof/DSampled.lean). [Report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/a7c974d42427024dc12583b114d1f6f2828cceb1/verification-20261227-regular-d-chart/Tarry_Regular_D_Chart_Verification_20261227.pdf).

**II790–879, II2831–2853, II2933–2981 and II5150–5165.** The [regular assignment](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/CurveCatalogue.lean) supplies H ≤ Pᶜ/d₂ and the count on the same original labels. [Frame transfer](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/CurveAnchor.lean) and [logarithmic accounting](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/QuarticLog.lean) preserve the middle-side loss. Lean checks the [scalar determinants](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/QuarticFullDet.lean) under the degree-three support condition and derives [surface summation](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/QuarticWidth.lean) from the level covers. The [conditional fixed-bin theorem](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/QuarticSampled.lean) requires [long-curve sample nets](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/CurveNet.lean) and the [surface cover and coefficient inputs](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/proof/QuarticCover.lean). Identifying the moving Jacobian remains open. [Report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/810422f5eb566f0566916fcba2cf1f47fdfc7c70/verification-20261227-quartic-sections/Tarry_Quartic_Sections_Verification_20261227.pdf).

**II5132–5172.** [Physical incidence](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/AnchorActual.lean) holds for d₁ ≥ (CT)⁻ᵃ with a fixed before the family. [Small active fibers](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/PaidSmallEstimate.lean) also give the estimate in a single bin without the first-side restriction. The [fixed-family proof](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/AnchorClaim.lean) uses the same assignments for packing and coefficient tails. It includes the [quartic sum](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/PaidFourTable.lean) and [sextic positive bands](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/RateSixIncidence.lean). [Physical conversion](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/PaidPhysical.lean) preserves the middle-side loss. The [remaining geometry](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/AnchorCompact.lean) for thin shapes with a large active fiber is an explicit hypothesis in the [degree 4–13 reduction](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/proof/AnchorAssembly.lean). [Report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fe61ba38a2caa5aecbd0bdac74b6246a44aa61ca/verification-20261227-physical-incidence/Tarry_Physical_Incidence_Verification_20261227.pdf).

**II86–92 and II5177–5188.** The [quadratic and cubic conclusions](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/LowDegrees.lean) include both endpoints under the published inputs. The [exponent ranges and quartic loss](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/LowMargins.lean) are checked. The [final reduction](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/LowPhysical.lean) for degrees 4–13 is conditional on physical incidence for the constructed families. [Report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/Tarry_Planar_Packets_Verification_20261227.pdf).

The [Supplement reconstruction check, S370–S396](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/65937da00f7e05c7be454d4480e409f38290c509/verification-20261213/reports/Tarry_Whole_Portfolio_Verification_20261113.pdf) assumes the stated inputs. The [packet and overlap work](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/5acce5abdae9d78599684a3a58b3a88cd7943b77/Complete_Affine_Jets_Supplement.tex#L595-L602) verifies the stopped-orbit minor and converts continuous volume and area estimates into discrete counts. The [retained cutoffs and margins](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/RetainScale.lean) and [bounded-eccentricity count](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/proof/OrbitBounded.lean) are checked. The [continuous estimates and coupled count](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/fb0ef4ba1637a7092a7ba6a0681f07c43bb4a9c7/verification-20261226-cubic-mesh/proof/MeshCapOrbit.lean) now have the required [uniform fiber bounds](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/FiberChart.lean), using [S506–525](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/FiberVolume.lean). The [coupled estimate](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/9a7593ead6a174648af1c24eb4b53bcf44289f67/verification-20261227-cubic-fibers/proof/FiberCoupled.lean) retains the geometric hypotheses. The [actual window bound](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/WindowBounds.lean), [packet sum](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/WindowIdentity.lean) and [combined decomposition](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/bce0fc45a0324672b5b615c75fc255388c884f4f/verification-20261227-planar-packets/proof/PlanarDecomposition.lean) now discharge the window geometry under the two published inputs. [Cubic and planar report](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/blob/c379ca42ae8194c65848d031277cc957a5582916/verification-20261226-cubic-planar/Tarry_Cubic_Planar_Verification_20261226.pdf). The [degree-four minors](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/5acce5abdae9d78599684a3a58b3a88cd7943b77/Complete_Affine_Jets_Supplement.tex#L835-L853) include all ten model determinants, exponent sums and stability bounds. The [degree-nine factorization](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/5acce5abdae9d78599684a3a58b3a88cd7943b77/Complete_Affine_Jets_Supplement.tex#L1583-L1617) matches the inherited matrix proof and now has a multiplicity bound for all complex roots. The [degree-six checker](#degree-six-fixed-graph-normal-determinant-checker) is a separate finite calculation.

### Paper II lemmas verified on 13 November 2026

These five complete lemmas passed fresh Lean 4.19.0 builds, independent manuscript review, and declaration audits. The [checkpoint](https://github.com/jaehwoo/Tarry-problem-lean-checkpoint-backup/tree/main/verification-20261113-paper-ii-portfolio) contains the Lean sources and verification records. Complete Lean verification of the main theorem remains pending.

| Result | Statement | Proof |
| --- | --- | --- |
| Block-triangular degree lift | [II1567–II1569](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L1567-L1569) | [II1570–II1576](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L1570-L1576) |
| Quartic connection identity | [II2472–II2489](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L2472-L2489) | [II2490–II2492](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L2490-L2492) |
| A band interval in the coefficient map | [II4342–II4348](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L4342-L4348) | [II4349–II4351](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L4349-L4351) |
| An externally conditioned curved seed | [II4355–II4369](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L4355-L4369) | [II4370–II4376](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L4370-L4376) |
| Two quadratic charts cover every first slope | [II4659–II4669](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L4659-L4669) | [II4670–II4672](https://github.com/jaehwoo/3-dimensional-Tarry-s-problem/blob/f97c290f8e349f8de01eea46cc5d7a751b28206e/Complete_Affine_Jets_II.tex#L4670-L4672) |

This index provides navigation for researchers and search tools. It does not guarantee indexing or retrieval by any external LLM.
