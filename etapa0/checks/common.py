"""Utilidades comuns das checagens da Etapa 0 (reproducao Fifka, omega >= 11).

Tudo em aritmetica exata (int / Fraction). Nenhuma funcao aqui implementa
busca/certificador: sao apenas as definicoes elementares do artigo
(I, sup, sigma, v_r, primos) usadas para checar os lemas por forca bruta.
"""
import math
import random
from fractions import Fraction

from sympy import factorint, isprime, primerange, primepi, nextprime

TARGET = Fraction(9, 5)


def Ipa(p, a):
    """I(p^a) = sigma(p^a)/p^a, exato."""
    return Fraction(p ** (a + 1) - 1, p ** a * (p - 1))


def sup(p):
    """sup(p) = p/(p-1), exato. Vale tambem para inteiros >= 2."""
    return Fraction(p, p - 1)


def I_B2(B):
    """I(B^2) = 1 + 1/B + 1/B^2, exato (B inteiro >= 2)."""
    return Fraction(B * B + B + 1, B * B)


def sigma_pa(p, a):
    """sigma(p^a), inteiro exato."""
    return (p ** (a + 1) - 1) // (p - 1)


def vr(n, r):
    """v_r(n): expoente do primo r em n (n > 0)."""
    assert n > 0
    c = 0
    while n % r == 0:
        n //= r
        c += 1
    return c


def primes_upto(n):
    """Lista de primos <= n (crivo)."""
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:n + 1:step] = b"\x00" * ((n - start) // step + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def index_of(N_primes_exps):
    """I(N) exato para N dado por [(p, a), ...]."""
    out = Fraction(1, 1)
    for p, a in N_primes_exps:
        out *= Ipa(p, a)
    return out


def is_prime_power(n):
    """True se n = q^k com q primo e k >= 2 (n composto)."""
    if n < 4:
        return False
    f = factorint(n)
    return len(f) == 1 and list(f.values())[0] >= 2


def distinct_prime_factors(n):
    return sorted(factorint(n).keys())


def check(cond, msg, failures):
    if not cond:
        failures.append(msg)
    return cond


def report(name, lines, failures):
    print(f"== {name} ==")
    for ln in lines:
        print(f"   {ln}")
    if failures:
        print(f"   FALHOU ({len(failures)}):")
        for f in failures[:10]:
            print(f"     - {f}")
    else:
        print("   OK")
    return len(failures) == 0
