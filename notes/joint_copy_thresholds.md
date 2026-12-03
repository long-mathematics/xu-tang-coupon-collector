# Joint completion limits across fixed copy thresholds

The [canonical paper](../paper/extremes_and_moments_in_greedy_coupon_collection.pdf) proves the joint Poisson and Gumbel limits for a single greedy collection. Its section “Extremes at several copy levels” contains the conditional clock calculation, the transfer to trials, and a separate moment proof. The [companion proof audit](xu_tang_proof_audit.pdf) records the dependence and tie-breaking checks. The [original X1 handoff](https://github.com/long-mathematics/xu-tang-coupon-collector/blob/6fb568abb9c9f4d38865bab28a045e802e02af98/notes/joint_copy_thresholds.md) records the preliminary argument.

## Result

Each trial offers an independent batch of uniform types, sampled either as a subset or with replacement. Its size has a fixed law $\nu$ on $\lbrace 0,\ldots,d\rbrace$ with $\mu=\mathbb E J>0$. A nonempty batch contributes one least-collected offered type. Ties may use the current offers and the past. Fix $M$ independently of $n$, and continue the collection through level $M$. Write $C_{i,n}^{(m)}$ for the trial on which type $i$ receives copy number $m$ and $T_{n,m}$ for the last such trial. With

$$
B_{n,m}=\log n+(m-1)\log\log n,\qquad
f(x)=\frac{1-\mathbb E(1-x)^J}{\mu},\qquad
a_\nu=\exp\int_0^1\left(\frac{1}{f(x)}-\frac1x\right)dx,
$$

the point measures $\sum_i\delta_{\mu C_{i,n}^{(m)}/n-B_{n,m}}$ converge jointly in the product vague topology on $(-\infty,+\infty]$ to independent Poisson processes with intensities $\lambda_m e^{-x}dx$, where $\lambda_m=a_\nu/(m-1)!$. Each has zero mass at $+\infty$. The centered maxima converge jointly to independent $G_m$ with $\mathbb P(G_m\le x)=\exp(-\lambda_m e^{-x})$.

All mixed polynomial moments of any fixed vector of upper ranks and late counts converge. For counts, the sets are bounded below and have intensity-zero boundaries. In particular $(\mu/n)^2\mathrm{Cov}(T_{n,m},T_{n,\ell})\to0$ for distinct fixed levels. A consequence visible in consecutive completion times is

$$
\frac{\mu(T_{n,2}-T_{n,1})}{n}-\log\log n
\ \Rightarrow\ \log(E_1/E_2),
$$

where the $E_j$ are independent unit exponentials. This is a standard logistic law because $\lambda_1=\lambda_2$ and $\mathbb P(E_1/E_2\le t)=t/(1+t)$ for $t>0$.

## Where the independence enters

At a fixed fluid time $b$ project the history to its histogram below $M$. The downward jumps in the coordinate counting loads at most $m-1$ record the entire unlabelled list of arrival times for copy number $m$. This trajectory has a tie-invariant kernel, so symmetric ties suffice for the labelled construction. In a state with $K$ unfinished types use one fresh Poisson process per unfinished type. If its initial load is $s_i$, write $P_{i,k}$ for its threshold at index $k$ and $R_{i,k}$ for the actual elapsed time to that copy. On the sparse entrance event the rate bounds give

$$
0\le R_{i,k}-P_{i,k}\le\Delta
=\frac Cn\int_b^\infty K(h) dh
\le\frac{2C}{n}\sum_i P_{i,M-s_i},\qquad
\lVert\Delta\rVert_{p\mid\mathcal F_b}\le C_{M,d,p}K/n .
$$

The sum runs over unfinished types. On every entrance state their future threshold arrays are independent across types conditional on the entrance history. Within a type the same array supplies every level.

For a single Poisson process with times $P_k$, let its initial load be $s<m<\ell$. Set $t=B_{n,m}+x-b$, $u=B_{n,\ell}+y-b$, $h=u-t$ and $L=\log n$. Once $0\le t\le u$, independent increments give exactly

$$
\mathbb P(P_{m-s}>t,\ P_{\ell-s}>u)
=e^{-u}\sum_{a=0}^{m-s-1}\frac{t^a}{a!}
         \sum_{k=0}^{\ell-s-1-a}\frac{h^k}{k!}.
$$

There is also a sharp asymptotic for this **ideal clock**. In each inner sum the highest power dominates since $h\sim(\ell-m)\log L$. Successive leading terms are larger by order $t/h$, so the outer sum is dominated by $a=m-s-1$. Using $ne^{-u}=e^{b-y}L^{-(\ell-1)}$ gives

$$
n\mathbb P(P_{m-s}>t,\ P_{\ell-s}>u)
\sim
\frac{e^{b-y}(\ell-m)^{\ell-m}}{(m-s-1)!(\ell-m)!}
L^{-s}\left(\frac{\log L}{L}\right)^{\ell-m}.
$$

All comparisons here are uniform for $x,y$ in fixed compact sets, at fixed $b$. At one level the corresponding scaled probability is asymptotic to $e^{b-x}L^{-s}/(m-s-1)!$. Thus the zero-load class supplies all leading intensity, but a double exceedance still vanishes there. Expanding the conditional one-type Laplace factor and multiplying across types gives the product Poisson functional. The limit of the zero-load fraction is deterministic, removing the possibility of a common random multiplier.

## Transfer and review

At fixed $b$, the provisional intensities are $e^bv_0(b)e^{-x}dx/(m-1)!$. The common clock error is controlled by the unfinished fraction below $M$. The expected number of ideal points above any fixed lower cutoff has a finite limit bounded as $b$ increases. This justifies comparing all Laplace tests with the same displacement tolerance, first letting $n\to\infty$, then $b\to\infty$, and finally sending the tolerance to zero. The fluid equation gives $e^bv_0(b)\to a_\nu$. One independent calendar stopped at $T_{n,M}$ transfers every arrival to trial time.

For the moments the proof fixes one admissible $b$. Existing centered single-level rank bounds give uniform integrability for ranks. For counts the gamma moment generating function makes a large common displacement exponentially unlikely. On its complement an ideal count at a shifted threshold dominates, with bounded moments of all orders. The calendar's maximal error has sufficiently high moments to compensate for the bound of $n$ points on a bad event. See the [analytical and finite review record](../audit/AUDIT.md#joint-copy-level-review).

## Prior work and further questions

Ilienko's Theorems 3 and 6 give the respective ordinary-coupon Gumbel and unthinned point-process limits in countably many coordinates. Setting $J\equiv1$ gives $\mu=a_\nu=1$ and his index $r=m-1$. Guetz's conditional rank matching after adding a second arrival in a Luce permutation motivated examining intermediate thresholds. The greedy proof uses its own rates and double-exceedance estimate. [Ilienko](https://vmsta.org/journal/VMSTA/article/358/text) · [Guetz](https://learnedresponselabs.github.io/papers/luce_cycles_temperature_path.html) · [broader research handoff](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/notes/clock_research_handoff.md)

The proved laws for each fixed family imply countable product convergence and transfer through independent geometric holding, even when activation tends to zero. A quantitative approximation for a growing family would require uniform control of the entrance error, factorials in the gamma tails, and the sum of all pair overlaps. Allowing growing batch sizes would also change the sparse-rate constants. These are open directions. [Further directions](../audit/FURTHER_DIRECTIONS.md)
