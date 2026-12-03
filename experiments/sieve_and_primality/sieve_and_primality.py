#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Experiment E1 — sieve of Eratosthenes and Miller-Rabin primality.

Illustrates the two workhorses every key generator uses, in isolation:
generating candidate primes (sieve) and testing primality (Miller-Rabin
on self-generated random integers). Educational only — see
EXPERIMENT_PROTOCOL.md. Standard library only, no network, deterministic
seed.
"""
import random
import time


def sieve(limit):
    """Sieve of Eratosthenes up to `limit`."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return [i for i, f in enumerate(flags) if f]


def is_probable_prime(n, rounds=40, rng=None):
    """Miller-Rabin probabilistic primality test (self-generated bases)."""
    rng = rng or random.Random(0xC0FFEE)
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(rounds):
        a = rng.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def main():
    rng = random.Random(20261203)  # deterministic seed — reproducible run

    t0 = time.perf_counter()
    primes = sieve(1_000_000)
    t1 = time.perf_counter()
    print("sieve(1e6): %d primes in %.1f ms" % (len(primes), (t1 - t0) * 1e3))
    print("  largest below 1e6:", primes[-1])

    # Miller-Rabin on self-generated random integers of several sizes.
    # These are OUR integers — nothing here touches any external key.
    print("miller-rabin on self-generated random integers:")
    for bits in (64, 256, 1024):
        t0 = time.perf_counter()
        tested = 0
        probable = 0
        while tested < 20:
            n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1  # odd, `bits` long
            tested += 1
            if is_probable_prime(n, rng=rng):
                probable += 1
        t1 = time.perf_counter()
        print("  %4d-bit: 20 candidates, %d probable primes, %.1f ms/candidate"
              % (bits, probable, (t1 - t0) * 1e3 / 20))

    print("\nconcept illustrated: key generators sieve/small-test, then run")
    print("probabilistic tests on large self-generated candidates. This")
    print("experiment runs in isolation on its own data (charter rule 2).")


if __name__ == "__main__":
    main()
