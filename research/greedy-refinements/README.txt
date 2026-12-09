REFINEMENT AUDIT FOR GREEDY COUPON COLLECTION

Prepared for Christopher D. Long, November 22, 2026.
Baseline repository: https://github.com/long-mathematics/xu-tang-coupon-collector
Reviewed commit: 6b10bec5c3d58361ebeb92b90d56f85ea1b6a07c

This package contains the complete source of the companion mathematical
review note and newly written reproducibility tools. It does not change
the canonical repository. The new arguments are analytically checked
research proofs, not peer review or proof-assistant verification.

CONTENTS

greedy_coupon_refinement_audit.tex: main review-note source.
quantitative_fluid.tex: full n^(-1/3) quantitative fluid theorem and proof.
finite_and_beta.tex: global mean certificate, rate coefficient, exact beta1.
unbounded_and_counterexample.tex: sharp logarithmic batch moment theorem
  and an exact counterexample to a universal O(1/n) fluid mean error.
exact_dp.c: independently implemented floating-point finite-state recursion
  for fixed batch size and target multiplicity 1, 2, or 3. The underlying
  histogram recursion is due to Xu and Tang (2011), not a new algorithm.
fluid_check.py: rescaled fluid ODE, means, variances, and beta constants.
verify_global_mean.py: self-contained exact rational checks of 2,054 states.
reproduce.py: runs the checks and optional large comparison table.
numerical_results.json: large-table results obtained during the audit.

BUILD THE NOTE

With a normal TeX Live installation including the AMS, Latin Modern,
geometry, microtype, hyperref, and booktabs packages:

  pdflatex -halt-on-error greedy_coupon_refinement_audit.tex
  pdflatex -halt-on-error greedy_coupon_refinement_audit.tex

RUN THE CHECKS

Requires Python 3, NumPy, SciPy, mpmath, and a C compiler called cc.
The global exact mean verification requires only the Python standard library.

  python3 verify_global_mean.py
  python3 reproduce.py

To compare the independent C solver with the baseline rational recursion:

  python3 reproduce.py --repo /path/to/xu-tang-coupon-collector

To reproduce all four large dynamic-program rows as well:

  python3 reproduce.py --full --repo /path/to/xu-tang-coupon-collector

The n=30,000, m=2 cases use quadratic time and linear memory. The n=2,000,
m=3 case uses cubic time and quadratic memory. The large cases evaluate
the exact recursion in floating point; they are not rational arithmetic
and are not Monte Carlo simulations. All table means use mu E[D]/n.
Poissonized variance and scaled discrete variance are reported separately.

The mathematical proofs, scope limitations, sources, and interpretation
are in the review note. Numerical evidence does not establish an asymptotic
error rate on its own.
