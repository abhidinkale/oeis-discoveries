#!/usr/bin/env python3
"""
Verification script for OEIS A377466:
Numbers k such that there is more than one perfect power in (prime(k), prime(k+1)).
Uses the Inverse Power Gap algorithm.
"""

import math
import sympy

def run_inverse_gap_search(limit=10**18, max_dist=300):
    print(f"Running Inverse Power Gap search up to {limit} (max gap distance {max_dist})...")
    close_pairs = []

    for e in range(3, 60):
        b = 2
        while True:
            v = b**e
            if v > limit:
                break
            s = int(math.isqrt(v))
            for sq in (s * s, (s + 1) * (s + 1)):
                if sq != v:
                    d = abs(sq - v)
                    if d <= max_dist:
                        pair = tuple(sorted((v, sq)))
                        close_pairs.append((pair[0], pair[1], d))
            b += 1

    close_pairs = sorted(list(set(close_pairs)), key=lambda x: x[0])
    print(f"Generated {len(close_pairs)} candidate power pairs with distance <= {max_dist}.")

    found = []
    for x1, x2, d in close_pairs:
        p_next = sympy.nextprime(x1)
        if p_next > x2:
            p = sympy.prevprime(x1)
            if sympy.nextprime(p) == p_next:
                k = sympy.primepi(p)
                found.append((k, p, x1, x2, d))
                print(f"Confirmed OEIS term: k={k:8d} | p={p:<12d} | powers=({x1}, {x2}) | dist={d}")

    found.sort()
    print("\nSummary of all discovered / verified terms below limit:")
    for k, p, x1, x2, d in found:
        print(f"  k = {k} (prime {p})")

    return found

if __name__ == "__main__":
    run_inverse_gap_search(10**18)
