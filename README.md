# crack128-factor

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/xiaoli-fff/crack128-factor/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/xiaoli-fff/crack128-factor/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fastest-Python factorizer for up to 128 integers below 2^62. Pure
stdlib Python: one C-level gcd against the primorial of the odd
primes below 2000 strips all small factors at once, deterministic
Miller-Rabin (size-tiered proven base sets, Sinclair's 7 bases above
3.47e12) certifies primes, and Pollard-Brent with batched gcd splits
the rest. Duplicate inputs are cached; seeds are deterministic.

## Run it

```sh
python3 -P -s main.py
```

Reads the single file in `/input/` (`N` then `N` integers) and writes
`/output/<id>.out` with the prime factors of each integer, in
non-decreasing order with multiplicity, one line per integer. Set
`INPUT_DIR` / `OUTPUT_DIR` to override the directories for local runs.

<sub>Entered on [make.fun](https://make.fun/?ref=xiaoli-fff&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
