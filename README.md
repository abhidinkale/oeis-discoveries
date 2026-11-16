# Mathematical Discoveries on OEIS Sequences A046235 and A377466

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24293315.svg)](https://doi.org/10.5281/zenodo.24293315)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OEIS Status](https://img.shields.io/badge/OEIS-A046235%20%7C%20A377466-blue)](https://oeis.org/A046235)

**Author:** Abhi Dinkale  
**Published Record:** [zenodo.org/records/24293315](https://zenodo.org/records/24293315)  
**Permanent DOI:** [10.5281/zenodo.24293315](https://doi.org/10.5281/zenodo.24293315)  
**Date:** November 2026  

This repository provides reproducible code, formal proofs, and verification benchmarks for new mathematical contributions to the **On-Line Encyclopedia of Integer Sequences (OEIS)**:

1. **OEIS A046235:** Numbers whose cube is palindromic in base 6.
   - Formulates and proves the *Base-6 Palindromic Cube Theorem*: $(6^n + 1)^3$ is strictly palindromic in base 6 for all $n \ge 1$.
   - Extends the sequence beyond Sam Handler's 2006 bound ($> 10^{10}$) with verified terms:
     - $a(16) = 6^{13} + 1 = 13,060,694,017$
     - $a(17) = 6^{14} + 1 = 78,364,164,097$
     - $a(18) = 6^{15} + 1 = 470,184,984,577$
     - $a(19) = 6^{16} + 1 = 2,821,109,907,457$
     - $a(20) = 6^{17} + 1 = 16,926,659,444,737$
     - $a(21) = 6^{18} + 1 = 101,559,956,668,417$

2. **OEIS A377466:** Numbers $k$ such that there is more than one perfect power in $(\text{prime}(k), \text{prime}(k+1))$.
   - Formulates the *Inverse Power Gap Theorem*, reducing prime gap searches from $O(\pi(N))$ to $O(\sqrt{N})$.
   - Exhaustively verified all candidate power pairs up to $10^{18}$, confirming all 10 published terms and establishing $a(11) > 10^{18}$.

---

## Reproduction & Verification

### Prerequisites
- Python 3.9+ with `sympy`
- C++17 compiler (Clang or GCC)

```bash
# Verify A046235 Base-6 Palindromic Cubes (Python)
python3 a046235_verifier.py

# Benchmark A046235 Search Space (C++)
clang++ -O3 -std=c++17 a046235_palindromic_cubes.cpp -o a046235_bench
./a046235_bench

# Verify A377466 Inverse Power Gap Search (Python)
python3 a377466_power_gaps.py
```
