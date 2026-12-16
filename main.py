import sys, os
from math import gcd

# small primes up to 1000 for quick trial division
_small = []
for _n in range(2, 1000):
    _ok = True
    for _p in _small:
        if _p * _p > _n:
            break
        if _n % _p == 0:
            _ok = False
            break
    if _ok:
        _small.append(_n)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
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


def rho(n):
    """Brent's pollard rho with rotating constants. Returns a non-trivial divisor."""
    if n % 2 == 0:
        return 2
    for c in (1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
        y = 2
        r = 1
        q = 1
        g = 1
        m = 128
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
    return n


def factor(n, out):
    if n == 1:
        return
    if n < 4:
        out.append(n)
        return
    for p in _small:
        if n % p == 0:
            while n % p == 0:
                out.append(p)
                n //= p
            if n == 1:
                return
            break
        if p * p > n:
            out.append(n)
            return
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    # perfect square shortcut
    r = int(n ** 0.5)
    while r * r < n:
        r += 1
    while r * r > n:
        r -= 1
    if r * r == n and r > 1:
        factor(r, out)
        factor(r, out)
        return
    d = rho(n)
    if d == n:
        # fallback: brute force
        f = 2
        while f * f <= n:
            if n % f == 0:
                out.append(f)
                n //= f
                continue
            f += 1 if f == 2 else 2
        if n > 1:
            out.append(n)
        return
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    fs = []
    factor(n, fs)
    fs.sort()
    total = 1
    i = 0
    L = len(fs)
    while i < L:
        p = fs[i]
        e = 1
        i += 1
        while i < L and fs[i] == p:
            e += 1
            i += 1
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    fname = None
    for f in os.listdir(inp):
        if f.endswith(".in"):
            fname = f
            break
    if fname is None:
        return
    with open(os.path.join(inp, fname)) as fh:
        data = fh.read().split()
    n = int(data[0])
    xs = [int(v) for v in data[1:1 + n]]
    cache = {}
    res = []
    for x in xs:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        res.append(str(v))
    with open(os.path.join(outp, fname[:-3] + ".out"), "w", newline="\n") as fh:
        fh.write("\n".join(res))
        fh.write("\n")


main()
