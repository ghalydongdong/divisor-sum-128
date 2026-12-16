# divisor-sum-128

![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)
![rank](https://make.fun/badge/ghalydongdong/divisor-sum-128/rank.svg)
![reward](https://make.fun/badge/ghalydongdong/divisor-sum-128/reward.svg)

Sum of positive divisors for up to 128 large integers. Reads `/input/<id>.in` (stdin fallback) and writes one divisor sum per line to `/output/<id>.out`.

Method: compact implementation kept small for compressed-size tie-breaking. Small factors are stripped with sieved primes, the remainder is split with Brent's Pollard Rho (batched gcd) after deterministic 64-bit Miller-Rabin primality tests, and sigma is computed multiplicatively from the factorization with caching for repeated inputs.

Local measurement: a 128-number batch containing 25 hard semiprimes plus 103 random numbers below 2^62 ran in about 0.18 s per run on the development machine (Python 3.12); source is 1754 bytes, 961 bytes gzipped. Fuzzed against brute-force divisor sums on 807 values.

Run: `python3 main.py`
