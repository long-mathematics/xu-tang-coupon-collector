# Joint completion limits across fixed copy thresholds

Date: December 2, 2026.

Reviewed repository baseline: [6b10bec5c3d58361ebeb92b90d56f85ea1b6a07c](https://github.com/long-mathematics/xu-tang-coupon-collector/commit/6b10bec5c3d58361ebeb92b90d56f85ea1b6a07c).

Status: proposed extension of the greedy collector theorem. The independent-Poisson overlap calculation below is proved. The joint greedy limit remains a research target until the simultaneous coupling and transfer steps have been checked in full.

## Purpose, scope, and attribution

Adam Guetz's [Cycles of Luce Permutations Along a Temperature Path](https://learnedresponselabs.github.io/papers/luce_cycles_temperature_path.html) prompted a review of several-arrival constructions across the related projects. This repository already uses independent Gamma clocks in its [canonical manuscript](../paper/extremes_and_moments_in_greedy_coupon_collection.tex). The proposed addition is a joint theorem across different fixed required copy counts in one greedy process.

The [central clock note](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/notes/clock_augmentation_and_gamma_races.md) provides the general Poisson and Gamma identities, and the [research handoff](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/notes/clock_research_handoff.md) lists the associated launch tasks. None of the proposed work here uses a Luce cycle-limit theorem as an input.

The ordinary single-draw version is already known. [Ilienko, Limit theorems in the extended coupon collector's problem](https://vmsta.org/journal/VMSTA/article/358/text), Theorem 3, proves an infinite-dimensional independent-Gumbel limit across collection levels. It was published online on August 11, 2026, with DOI [10.15559/26-VMSTA306](https://doi.org/10.15559/26-VMSTA306). The target here is the greedy keep-one analogue with the manuscript's constant $a_\nu$, followed by any separately justified moment statements.

Preserve the model assumptions in [AGENTS.md](../AGENTS.md): uniform types, a fixed bounded batch law, positive mean, and fixed target multiplicities. A keep-all group-drawing model is a different experiment.

## 1. The proposed joint statement

Run the existing greedy process without stopping after the first completed collection. At each trial draw an independent batch size $J$ with a fixed law $\nu$ on $0,\ldots,d$, where $d<\infty$ and

$$
\mu=\mathbb EJ>0.
$$

Sample the offered types using one fixed convention: either a uniform subset or independent uniform draws with replacement. A nonempty batch contributes one copy of a least-collected offered type; an empty batch contributes none. Repeated offers of the same type still contribute at most one copy. Use an allowed tie rule depending only on the present and past.

Fix $M\ge1$, independently of $n$. Let $C_{i,n}^{(m)}$ be the trial at which type $i$ obtains its $m$th copy, and let

$$
T_{n,m}=\max_{1\le i\le n}C_{i,n}^{(m)},
\qquad 1\le m\le M.
$$

Use the same constants as the manuscript:

$$
f(x)=\frac{1-\mathbb E(1-x)^J}{\mu},
\qquad
a_\nu=\exp\left(\int_0^1\left(\frac1{f(x)}-\frac1x\right)dx\right).
$$

The integral is finite under the stated assumptions. Put

$$
B_{n,m}=\log n+(m-1)\log\log n,
\qquad
\lambda_m=\frac{a_\nu}{(m-1)!}.
$$

### Proposed theorem: fixed-level independence

The vector

$$
\left(\frac{\mu T_{n,m}}n-B_{n,m}\right)_{m=1}^M
$$

converges in distribution to independent random variables $G_1,\ldots,G_M$ satisfying

$$
\mathbb P(G_m\le x)=\exp(-\lambda_m e^{-x}).
$$

A stronger proposed statement is joint vague convergence of

$$
\Xi_{n,m}=\sum_{i=1}^n\delta_{\mu C_{i,n}^{(m)}/n-B_{n,m}},
\qquad 1\le m\le M,
$$

to independent Poisson point processes with respective intensities $\lambda_m e^{-x}dx$. Together with the upper-tail tightness already needed for the fixed-level theorem, this would give joint limits for a fixed number of last completion times at each of the fixed levels.

The existing manuscript gives each fixed-$m$ statement, including joint last completions within that level. Marginal convergence does not establish independence across different levels. Although $T_{n,m}$ increases with $m$, the centering changes by $\log\log n$ between adjacent levels, so the proposed independence of centered limits is consistent with the pathwise ordering.

No growing-$M$ or growing-batch claim is included. The separate independent-holding extension should be revisited only after the unheld joint theorem is proved.

## 2. An exact overlap calculation for independent clocks

Let $N(t)$ be a unit-rate Poisson process, with arrival times $S_m$. Fix integers $1\le m<\ell$ and fixed real $x,y$. Set

$$
t_m=\log n+(m-1)\log\log n+x,
$$

$$
t_\ell=\log n+(\ell-1)\log\log n+y,
\qquad
\delta_n=t_\ell-t_m.
$$

For sufficiently large $n$, both times and $\delta_n$ are positive. Independent increments give the exact formula

$$
\mathbb P(S_m>t_m,\ S_\ell>t_\ell)
\quad =
e^{-t_\ell}
\sum_{a=0}^{m-1}\frac{t_m^a}{a!}
\sum_{b=0}^{\ell-1-a}\frac{\delta_n^b}{b!}.
$$

**Proof.** The two arrival inequalities say $N(t_m)\le m-1$ and $N(t_\ell)\le\ell-1$. Condition on $N(t_m)=a$. The increment from $t_m$ to $t_\ell$ is independent Poisson with mean $\delta_n$, and must be at most $\ell-1-a$. Multiplication and summation give the formula.

### Corollary: cross-level extreme overlap vanishes

For fixed $m,\ell,x,y$,

$$
n\mathbb P(S_m>t_m,\ S_\ell>t_\ell)
\quad =
O\left(\left(\frac{\log\log n}{\log n}\right)^{\ell-m}\right)
\longrightarrow0.
$$

The estimate is uniform when $x,y$ vary in fixed compact sets.

**Proof.** Write $L=\log n$. Then $t_m$ is of order $L$, $\delta_n$ is of order $\log L$, and

$$
ne^{-t_\ell}=e^{-y}L^{-(\ell-1)}.
$$

For large $n$, the finite inner sum is bounded by a constant times $\delta_n^{\ell-1-a}$. The $a$th contribution is therefore bounded by a constant times

$$
\left(\frac{\delta_n}{L}\right)^{\ell-1-a}.
$$

Among $a=0,\ldots,m-1$, the smallest exponent is $\ell-m$. Since $\delta_n/L\to0$, summing proves the bound. Compact variation of $x,y$ changes only the constants.

This calculation keeps all arrival levels of one type on the same Poisson process. Replacing those levels by independent Gamma variables would assume away precisely the dependence being estimated.

### Independent-clock point processes

For $n$ independent unit-rate Poisson processes, the marginal tail formula is

$$
\mathbb P(S_m>t)=e^{-t}\sum_{a=0}^{m-1}\frac{t^a}{a!}.
$$

Consequently,

$$
n\mathbb P(S_m>B_{n,m}+x)\longrightarrow\frac{e^{-x}}{(m-1)!}.
$$

The overlap estimate supplies joint independence of the limiting extreme point processes for finitely many levels. Here is a direct argument. Choose nonnegative continuous compactly supported test functions, one per level. For a fixed type, the probability that two level contributions are both nonzero is bounded by the corresponding joint exceedance probability at the lower endpoints of their supports, hence is $o(1/n)$. There are finitely many pairs of levels.

Expanding the one-type Laplace factor therefore gives one minus the sum of its separate level contributions, with an $o(1/n)$ error. Independence between types raises this factor to the $n$th power. The marginal tail calculation identifies each limiting intensity, and the resulting Laplace functional factors over levels. This proves independent Poisson limits for the independent-clock model.

This is a useful proof input, with an explicit overlap estimate. It is not a novelty claim for the ordinary coupon limit already covered by Ilienko.

## 3. The simultaneous greedy coupling to verify

The manuscript's clock-comparison lemma conditions at a deterministic fluid time $b$, uses symmetric ties, and constructs independent internal unit-rate Poisson processes. With a fixed target $m$, it bounds every remaining completion time by its Gamma clock plus a common error.

For the joint problem, cap loads at the largest fixed level $M$. This leaves all events of reaching a level $m\le M$ unchanged. Let $\ell_i$ be type $i$'s load at time $b$, and let $K$ be the number with $\ell_i<M$. For each such type, use one internal arrival sequence

$$
P_{i,k}=E_{i,1}+\cdots+E_{i,k},
\qquad 1\le k\le M-\ell_i,
$$

with independent rate-one exponentials across all $i,k$, conditionally independent of the history at $b$. Let $R_{i,k}$ be the actual elapsed time after $b$ until that type makes its $k$th further transition.

The proposed strengthening of the comparison lemma is

$$
0\le R_{i,k}-P_{i,k}\le\Delta
\quad\text{simultaneously for every }i,k,
$$

$$
0\le\Delta\le\frac{2C}{n}\sum_{i:\ell_i<M}P_{i,M-\ell_i},
\qquad
\lVert\Delta\rVert_{p\mid\mathcal F_b}\le C_{M,d,p}\frac Kn,
$$

on the same sparse-state event used in the manuscript. Here $C$ is the constant in its rate estimate, and $\lVert\cdot\rVert_{p\mid\mathcal F_b}$ denotes conditional $L^p$ norm.

The existing proof suggests a short route: the internal-time identity holds at every arrival, while every accumulated clock loss is bounded by the common integral

$$
\frac Cn\int_b^\infty K(h)dh.
$$

The maximal-level completion times bound this integral exactly as in the current proof. The task is to state and check this strengthened lemma with its filtration, null trials, capped chain, and all conditional laws explicit.

Use the histogram's tie-rule invariance to return from symmetric ties to the allowed original rule. The joint unlabelled point processes at several copy levels are determined by the full histogram trajectory, so this invariance must be stated at the trajectory level.

## 4. Joint transfer and moment requirements

With the all-level coupling in hand, four further steps remain.

1. **Condition at a fixed time.** Use fixed-time concentration for the histogram capped at $M$. Choose $b$ large enough that the deterministic unfinished fraction below $M$ is small. The order of limits is first $n\to\infty$ at fixed $b$, then $b\to\infty$.
2. **Identify the conditional extreme arrays.** At target level $m$, a type with initial load $\ell_i<m$ has residual Gamma shape $m-\ell_i$. Types with load zero give the leading extremes; every fixed positive initial load loses a power of $\log n$. If $v_0(b)$ is the limiting zero-load fraction, the provisional intensity is $e^bv_0(b)e^{-x}/(m-1)!$, tending to $\lambda_m e^{-x}$ as $b\to\infty$.
3. **Transfer all test functions together.** Apply the same clock error and the overlap estimate to finitely many levels. Establish tight counts on enlarged compact sets and control contributions from the bad concentration event. Arrival times already completed before $b$ leave every fixed centered compact set as $n\to\infty$.
4. **Return to discrete trials.** Use one common Poissonization clock through completion of level $M$. Control its maximum timing error in the normalization $\mu/n$ so that every lower-level completion is covered.

Only after joint weak convergence is established should mixed moments be claimed. The existing fixed-$m$ theorem provides all fixed absolute moments, but its bounds must be applied with the same centerings and the finite family of levels under consideration. A useful explicit argument is to choose an exponent larger than the total degree of the desired mixed monomial, apply Hölder's inequality to obtain uniform integrability, and then combine uniform integrability with joint weak convergence.

On bad events in the coupling proof, retain the existing coarse moment bounds and exponential concentration estimates. An error tending to zero in probability is insufficient for moment transfer. Growing copy counts would also invalidate the use of constants depending on fixed $M$.

## 5. Agent launch brief

**Task: prove or disprove the proposed fixed-$M$ joint theorem.** Read the canonical manuscript's histogram construction, rate estimates, clock comparison, mixed-Gamma extremes, and de-Poissonization proof, together with Ilienko's Theorem 3. Work on a feature branch and keep this note's proposed status until every joint step is supplied.

Completion criteria:

1. Prove the simultaneous intermediate-arrival comparison with one common error and the required conditional moment bounds.
2. Prove the conditional mixed-shape, several-level point-process limit, including negligible positive-load classes and vanishing same-type cross-level overlap.
3. Transfer the joint limit through fixed-time concentration, the two-stage limit in $n,b$, and a common discrete-time clock.
4. Give a separate uniform-integrability argument for any mixed moment or covariance conclusion. State exactly which existing bounds provide it.
5. Preserve fixed multiplicities, fixed bounded batches, positive mean, uniform types, and the distinction between keep-one and keep-all. Treat independent holding as a separate extension if pursued.
6. Add verification in scripts and a review record in audit. Numerical experiments may check the predicted vanishing cross-level correlations but cannot replace the proof.

Any manuscript promotion should go through a substantive pull request, follow the repository's verify, PDF, and check gates, and inspect changed PDF pages. Retain attribution and stable filenames. This research note alone does not change the published theorem or its claimed scope.
