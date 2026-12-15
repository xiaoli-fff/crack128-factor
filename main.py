import os
from math import gcd, isqrt

# Odd primes below 2000 and their product (primorial). One C-level gcd
# against the primorial extracts every small prime factor at once,
# which beats a Python trial-division loop over the same primes and
# saves Pollard steps on factors in the 1000..2000 range.
_s = bytearray(b"\x01") * 2000
_s[0:2] = b"\x00\x00"
for _i in range(3, 45, 2):
    if _s[_i]:
        _s[_i * _i:2000:2 * _i] = b"\x00" * len(_s[_i * _i:2000:2 * _i])
PRIMES = [i for i in range(3, 2000, 2) if _s[i]]
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p
del _s, _i, _p


def is_prime(n):
    # Deterministic Miller-Rabin. n is odd, >= 2000^2, and has no
    # prime factor below 2000 (callers guarantee this), so every base
    # below is already < n and nonzero mod n. Base sets are the
    # proven deterministic ones for each size range; the final set
    # is Sinclair's 7-base set, valid for all n < 2^64.
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 2152302898775:
        bases = (2, 3, 5, 7, 11)
    elif n < 3474749660383:
        bases = (2, 3, 5, 7, 11, 13, 17)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    # Pollard-Brent with batched gcd. Deterministic seeds only, so
    # output is byte-identical across runs. n is odd composite with
    # no prime factor below 2000.
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
            if r > 1 << 22:
                break
        if g == n:
            # Backtrack one step at a time to isolate the factor.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def factor_line(x):
    fac = []
    v = (x & -x).bit_length() - 1
    if v:
        fac = [2] * v
        x >>= v
    if x > 1:
        g = gcd(x, PRIMORIAL)
        if g > 1:
            gg = g
            for p in PRIMES:
                if p * p > gg:
                    break
                if gg % p == 0:
                    while x % p == 0:
                        fac.append(p)
                        x //= p
                    while gg % p == 0:
                        gg //= p
                    if gg == 1:
                        break
            if gg > 1:
                while x % gg == 0:
                    fac.append(gg)
                    x //= gg
    if x > 1:
        stack = [x]
        while stack:
            n = stack.pop()
            # No prime factor below 2000, so n < 2000^2 must be prime.
            if n < 4000000 or is_prime(n):
                fac.append(n)
            else:
                r = isqrt(n)
                if r * r == n:
                    stack.append(r)
                    stack.append(r)
                else:
                    d = pollard(n)
                    stack.append(d)
                    stack.append(n // d)
    fac.sort()
    return " ".join(map(str, fac))


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data[1:]))
    cache = {}
    lines = []
    for x in nums:
        line = cache.get(x)
        if line is None:
            line = factor_line(x)
            cache[x] = line
        lines.append(line)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines))
        f.write("\n")


if __name__ == "__main__":
    main()
