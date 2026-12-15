# PC-5587 — partial result

`main.pdf` proves strong and positive-measure unique continuation for local
energy solutions under the ball mass bound in Theorem 1. Corollary 2 covers
all particle numbers in physical dimension one under the question's exact
hypothesis. In higher dimensions it includes the local weak `L^(2d/3)`
endpoint, with no smallness restriction. These are sufficient conditions,
not a resolution of PC-5587 in full. No priority claim is made.

The key step is Lemma 4: the elliptic first-order factor is estimated
in the energy dual, leaving a positive commutator for the other factor.
Each ball-average trace estimate contributes a factor `tau^(-1/4)`;
together they match the Carleman loss. The radial change of variables
leaves a small factor independent of `tau`. Section 5 explains why the
general form hypothesis cannot simply be substituted into this step.

## Counterexample checks

- A smooth flat radial cutoff produces a nonintegrable wall. A linear
  cutoff has a surface term in its distributional Laplacian. More generally
  for a radial solution with radial locally integrable potential, the ODE
  for the function and its radial flux has integrable coefficients on
  every compact interval of positive radii. Zero Cauchy data propagate.
- For the smooth compact-support construction of Koch and Tataru,
  *Sharp counterexamples in unique continuation for second order elliptic
  equations*, Theorem 1(a), in dimension `n >= 3`, take their common bump
  radius `s = epsilon_k` at level `k`, much smaller than `a_k`. On a source
  ball, (4) and the source formula in the proof of Proposition 7 give
  `integral |Delta u| >= c D_k`, where `D_k = 2^(-2k) a_k^(n-1)`.
  Proposition 6 gives `sup |u| <= C D_k s^(2-n)` there. Hence the mass of
  `|Delta u/u|` is at least `c s^(n-2)`. An infinitesimal absolute form
  bound requires **uniform little-o** of this quantity: test a cutoff
  equal to one on the ball, supported on the doubled ball, divide by
  `s^(n-2)`, send `s` to zero, then send the relative bound to zero.
  This check uses a lower bound, not just a large upper estimate.
- A positive-measure zero set without interior still gives infinite-order
  vanishing by Section 2. The missing step for general form bounds is
  continuation from that point, not the density-point reduction.

The relevant conjecture is in Lewin–Lieb–Seiringer, arXiv:1912.10424,
Appendix A.1. The many-body comparison is with Garrigue, arXiv:1804.07564
and arXiv:1901.03207. Carvalho Corso, arXiv:2607.12852, Corollary 2.5,
addresses non-interacting Hohenberg–Kohn uniqueness, not this implication.

## Verification

Run `python3 verify.py` with Python 3 and pdfLaTeX (including AMS packages
and geometry). It checks the manifest, rebuilds in a temporary directory,
checks the final log and compares the PDF byte for byte. Different TeX
versions or fonts may change the bytes. These are packaging checks, not
formal verification of the mathematical proof.
