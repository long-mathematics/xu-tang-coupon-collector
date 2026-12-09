#!/usr/bin/env python3
"""Exact rational checks of the global gamma-maximum mean certificate.

This standard-library-only script evaluates arbitrary residual-quota states
by the Xu--Tang histogram recursion and computes the independent gamma
maximum by separate inclusion--exclusion integration.  The default suite
contains 2,054 cases, including dense states, for n=2,...,10, fixed batch
sizes at most four, both sampling conventions, at most four unfinished
types, and residual quotas at most three.

Finite checks supplement, and do not replace, the mathematical proof.
"""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb, factorial


@lru_cache(maxsize=None)
def gamma_max_mean(quotas):
    """Integrate the independent integer-shape gamma maximum exactly."""
    answer = Fraction(0)
    for size in range(1, len(quotas) + 1):
        for subset in combinations(quotas, size):
            polynomial = [Fraction(1)]
            for quota in subset:
                factor = [Fraction(1, factorial(j)) for j in range(quota)]
                product = [Fraction(0)] * (len(polynomial) + len(factor) - 1)
                for j, a in enumerate(polynomial):
                    for k, b in enumerate(factor):
                        product[j + k] += a * b
                polynomial = product
            integral = sum(
                a * Fraction(factorial(j), size ** (j + 1))
                for j, a in enumerate(polynomial)
            )
            answer += (-1) ** (size + 1) * integral
    return answer


def model_solver(n, batch_size, replacement):
    """Return exact F_n and the arbitrary-state continuous mean solver."""

    @lru_cache(maxsize=None)
    def total_rate(k):
        if replacement:
            avoidance = Fraction(n - k, n) ** batch_size
        elif n - k >= batch_size:
            avoidance = Fraction(comb(n - k, batch_size), comb(n, batch_size))
        else:
            avoidance = Fraction(0)
        return Fraction(n, batch_size) * (1 - avoidance)

    @lru_cache(maxsize=None)
    def mean(quotas):
        if not quotas:
            return Fraction(0)
        result = Fraction(1)
        lower = 0
        # Larger residual quotas correspond to lower current loads.
        for quota in sorted(set(quotas), reverse=True):
            count = quotas.count(quota)
            class_rate = total_rate(lower + count) - total_rate(lower)
            next_quotas = list(quotas)
            next_quotas.remove(quota)
            if quota > 1:
                next_quotas.append(quota - 1)
            result += class_rate * mean(tuple(sorted(next_quotas)))
            lower += count
        return result / total_rate(len(quotas))

    return total_rate, mean


def check_suite(n_max=10, max_batch=4, max_unfinished=4, max_quota=3):
    cases = 0
    largest_ratio = Fraction(0)
    largest_case = None
    for n in range(2, n_max + 1):
        for batch_size in range(1, min(n, max_batch) + 1):
            kappa = Fraction(batch_size - 1)
            for replacement in (False, True):
                total_rate, mean = model_solver(n, batch_size, replacement)
                for unfinished in range(1, min(n, max_unfinished) + 1):
                    certificate = max(
                        1 / total_rate(k) - Fraction(1, k)
                        for k in range(1, unfinished + 1)
                    )
                    for quotas in combinations_with_replacement(
                        range(1, max_quota + 1), unfinished
                    ):
                        case = (n, batch_size, replacement, quotas)
                        actual = mean(quotas)
                        ideal = gamma_max_mean(quotas)
                        error = actual - ideal
                        work = sum(quotas)
                        global_bound = kappa * work / n
                        assert 0 <= error <= global_bound, (
                            "global bound", case, error, global_bound
                        )
                        assert error <= certificate * work, (
                            "exact coefficient", case, error, certificate * work
                        )
                        if not replacement:
                            subset_bound = (
                                kappa
                                * Fraction(unfinished - 1, (n - 1) * unfinished)
                                * work
                            )
                            assert error <= subset_bound, (
                                "subset bound", case, error, subset_bound
                            )
                        if kappa * unfinished < 2 * n:
                            sparse_bound = (
                                kappa * work / (2 * n - kappa * unfinished)
                            )
                            assert error <= sparse_bound, (
                                "Bonferroni bound", case, error, sparse_bound
                            )
                        if global_bound and error / global_bound > largest_ratio:
                            largest_ratio = error / global_bound
                            largest_case = case
                        cases += 1
    return cases, largest_ratio, largest_case


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--n-max", type=int, default=10)
    parser.add_argument("--max-batch", type=int, default=4)
    parser.add_argument("--max-unfinished", type=int, default=4)
    parser.add_argument("--max-quota", type=int, default=3)
    args = parser.parse_args()
    if args.n_max < 2 or min(
        args.max_batch, args.max_unfinished, args.max_quota
    ) < 1:
        parser.error("Require n-max >= 2 and all other bounds >= 1")
    cases, ratio, case = check_suite(
        args.n_max, args.max_batch, args.max_unfinished, args.max_quota
    )
    print(f"PASS: {cases:,} exact rational arbitrary-state comparisons.")
    print("PASS: global, exact-coefficient, subset, and Bonferroni bounds.")
    print(f"Maximum observed error/global-bound ratio: {float(ratio):.15g}")
    print(f"Attained at (n, batch size, replacement, quotas): {case}")


if __name__ == "__main__":
    main()
