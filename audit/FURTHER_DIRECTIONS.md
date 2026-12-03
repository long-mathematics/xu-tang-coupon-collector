# Further directions and limits

The fixed-parameter completion theorem, its moments and late point process
are proved jointly across fixed copy levels in the canonical paper. The
following questions remain open.

## Quantitative convergence

The proof takes the population limit first at fixed fluid time and then
sends that time to infinity. A rate would require estimates uniform in a
growing entrance time: concentration, the gamma-array approximation and the
amplitude error would need to be balanced together. For two fixed levels
separated by `k` the ideal same-type double-exceedance term has order
`(log log n / log n)^k` for initially empty types. A quantitative greedy
rate would also have to account for the common displacement and the
random entrance histogram. The clock lemma already
gives a quantitative error conditional on a sparse state, but this alone is
not a quantitative final Gumbel bound. Doumas–Spektor already treat refined
one-copy asymptotics, so any proposed new rate should be compared with that
work rather than presented as new for every parameter choice.

## Growing target multiplicity or batch size

The gamma extreme-value calculation uses a fixed integer shape. Growing
`m` changes its tail and centering. Countable product convergence controls
fixed coordinate projections, while a level selected with `n` requires a
uniform estimate. For a growing family one must also control the sum over
all overlap pairs and find an entrance at which the highest level is sparse.
Growing batch sizes change the rate constants and fluid estimates. Neither follows by substituting a sequence
into a theorem proved for fixed parameters. Growing multiplicity for the
ordinary single-draw collector has its own literature, including the 2026
Castro–Marinho preprint listed in the literature review. The interacting
greedy extension would require new uniform arguments.

## Nonuniform coupon probabilities

Uniform sampling makes the histogram sufficient and gives equal per-type
rates within a load class. Unequal probabilities remove this symmetry.
Independent comparison clocks would have different rates, with completion
extremes driven by the distribution of rare types. A theorem would need
explicit assumptions on that distribution and a new amplitude analysis.
Classical nonuniform coupon results do not automatically cover greedy
choice from several offers.

## Moving histogram fluctuations

The original all-layer stability program is stronger than what is needed
to locate the last completions. It may be useful for mesoscopic statistics,
but the common-interval stopping and nonlinear remainder estimates still
need a separate complete proof before any such theorem is claimed. A
square-root estimate with a logarithmic buffer is not a normal CLT.

## Certified finite computation

The exact histogram recursion implemented here is practical for small
parameters. Its state count still grows combinatorially. The paper's
sparse-state gamma bound can provide boundary values for a truncated
recursion with a rigorous additive error. Designing and benchmarking that
truncated solver, selecting a cost/error tradeoff and improving the constant
would be useful computational follow-up. The current exact calculator does
not implement this truncation and does not claim a new complexity bound.
