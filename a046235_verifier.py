#!/usr/bin/env python3
"""
Verification script for OEIS A046235:
Numbers whose cube is palindromic in base 6.
"""

def to_base(n, b=6):
    if n == 0:
        return [0]
    digits = []
    while n:
        digits.append(n % b)
        n //= b
    return digits[::-1]

def is_palindrome(digits):
    return digits == digits[::-1]

def verify_formula(max_n=20):
    print(f"Verifying k_n = 6^n + 1 for n = 1 to {max_n}...")
    all_ok = True
    for n in range(1, max_n + 1):
        k = 6**n + 1
        cube = k**3
        d = to_base(cube, 6)
        ok = is_palindrome(d)
        if not ok:
            print(f"FAILED at n={n}, k={k}")
            all_ok = False
        else:
            print(f"n={n:2d}: k = {k:<22d} | digits={len(d):2d} | Palindrome=OK")
    if all_ok:
        print("\nAll terms successfully verified as base-6 palindromic cubes!")

if __name__ == "__main__":
    verify_formula(18)
