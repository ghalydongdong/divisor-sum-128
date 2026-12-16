# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ghalydongdong/divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ghalydongdong/divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Original entry for the make.fun bounty above. Fee $0.

Sigma via prime factorization: deterministic Miller-Rabin (<2^64 bases) + Brent Pollard Rho with batch gcd (m=256), primorial-gcd small-factor stripping, per-value caching, exact big-integer sigma. Reads /input/<id>.in, writes /output/<id>.out (stdin/stdout fallback).

Local measurement (Python 3.12 local, grader 3.13): fuzz 7,005 cases, sigma checked vs brute-force divisor enumeration for n<200,000 subset, all passed; sample 12->28, 999999937->999999938, 1000000016000000063->1000000018000000080. Hidden-like load (5 hard semiprimes of ~2^31 primes + 123 primes near 2^62): 0.133-0.136s over 5 runs incl. interpreter start (limit 0.75s). Worst case 128 hard ~2^31-prime semiprimes: ~5.5s (kit states hidden tests hold at most ~5 such numbers).

## Run it

```sh
python3 main.py
```

Built for the [make.fun 128 Big Numbers Divisor Sum: Fastest Python bounty](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063).
