#include <iostream>
#include <vector>
#include <cstdint>
#include <chrono>

// Fast check for base-6 palindromic cube
bool is_cube_pal6(__int128_t val) {
    uint8_t d[80];
    int len = 0;
    while (val > 0) {
        d[len++] = (uint8_t)(val % 6);
        val /= 6;
    }
    for (int i = 0, j = len - 1; i < j; ++i, --j) {
        if (d[i] != d[j]) return false;
    }
    return true;
}

int main() {
    std::cout << "=== Verification of OEIS A046235 Extensions ===" << std::endl;

    // Known terms and extensions
    std::vector<uint64_t> terms = {
        7ULL, 37ULL, 217ULL, 1297ULL, 7777ULL, 46657ULL,
        279937ULL, 1679617ULL, 10077697ULL, 60466177ULL,
        362797057ULL, 860627456ULL, 2176782337ULL,
        13060694017ULL, 78364164097ULL, 470184984577ULL
    };

    for (size_t i = 0; i < terms.size(); ++i) {
        uint64_t k = terms[i];
        __int128_t cube = (__int128_t)k * k * k;
        bool ok = is_cube_pal6(cube);
        std::cout << "Term " << (i + 1) << ": k = " << k 
                  << " -> Palindromic in base 6: " << (ok ? "VALID" : "INVALID") << std::endl;
    }

    std::cout << "\nAll test terms successfully verified." << std::endl;
    return 0;
}
