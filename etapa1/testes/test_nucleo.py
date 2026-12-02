#!/usr/bin/env python3
"""Testes do nucleo (Etapa 1). Roda: python3 test_nucleo.py"""
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from nucleo import (TARGET, Ipa, sup, I_B2, sigma_pa, vr, primes_upto,
                    is_prime, primos_no_intervalo, fatorar,
                    phi_ciclotomico, pecas_sigma, lower_lift, H_de_q,
                    teste_inteiro, teste_inteiro_fracoes)
from sympy import primerange, factorint, isprime as sp_isprime

rng = random.Random(20261201)
falhas = []


def check(cond, msg):
    if not cond:
        falhas.append(msg)
        print("FALHA:", msg)


# I / sup / sigma
for p in primes_upto(50):
    for a in (2, 4, 6, 10):
        check(Ipa(p, a) == Fraction(sigma_pa(p, a), p ** a), f"Ipa {p}^{a}")
        check(sup(p) == Fraction(p, p - 1), f"sup {p}")
        check(Ipa(p, a) < sup(p) and Ipa(p, a) > Ipa(p, a - 2),
              f"monotonia {p}^{a}")
# pecas ciclotomicas: sigma = prod Phi_d
for p in primes_upto(30):
    for a in (2, 4, 6, 8, 10, 12, 24):
        prod = 1
        for d, phi in pecas_sigma(p, a):
            prod *= phi
        check(prod == sigma_pa(p, a), f"pecas {p}^{a}")
        for d, phi in pecas_sigma(p, a):
            check(phi_ciclotomico(d, p) == phi, f"phi {d}({p})")

# primos: intervalo vs sympy
for lo, hi in [(0, 100), (1000, 2000), (10 ** 6, 10 ** 6 + 5000),
               (102507528, 102507528 + 100000)]:
    got = primos_no_intervalo(lo, hi)
    exp = [int(q) for q in primerange(lo + 1, hi + 1)]
    check(got == exp, f"primos ({lo},{hi}]: {len(got)} vs {len(exp)}")
# is_prime vs sympy
for n in list(range(0, 500)) + [10 ** 9 + 7, 10 ** 9 + 9, 2 ** 31 - 1,
                                2 ** 32 + 15, 999999937, 999999939]:
    check(is_prime(n) == bool(sp_isprime(n)), f"is_prime {n}")

# fatorar: sigma de potencias pequenas vs sympy
for p in primes_upto(50):
    for a in (2, 4, 6):
        f, c = fatorar(sigma_pa(p, a))
        check(not c, f"cofator em sigma({p}^{a})")
        check(f == {int(k): v for k, v in factorint(sigma_pa(p, a)).items()},
              f"fatorar sigma({p}^{a})")

# lower_lift vs varredura (lift_A, Etapa 0)
def lift_A(pmin, l, s):
    strict = (s == 1)
    B = l
    while True:
        cand = B + 1
        ok = (pmin * I_B2(cand) > TARGET) if strict else (pmin * I_B2(cand) >= TARGET)
        if ok:
            B = cand
        else:
            return B

for _ in range(300):
    ps = rng.sample([5, 7, 11, 13, 17, 19, 23, 29, 31], rng.randint(1, 4))
    pmin = Fraction(1, 1)
    for p in ps:
        pmin *= rng.choice([Ipa(p, 2), sup(p)])
    l = rng.randint(2, 500)
    s = rng.choice([1, 2, 3])
    check(lower_lift(pmin, l, s) == lift_A(pmin, l, s),
          f"lift pmin={pmin} l={l} s={s}")

# teste inteiro vs fracoes (diferencial, como na Etapa 0)
def random_pmin():
    ps = rng.sample([5, 7, 11, 13, 17, 19, 23, 29, 31], rng.randint(1, 4))
    out = Fraction(1, 1)
    for p in ps:
        out *= rng.choice([Ipa(p, 2), sup(p)])
    return out

def random_rho0():
    while True:
        m = rng.randint(2, 500)
        n = rng.randint(m + 1, 2 * m - 1)
        f = Fraction(n, m)
        if 1 < f < 2:
            return f

n_div = 0
primos_1e6 = list(primerange(5, 10 ** 6))
for _ in range(4000):
    pmin = random_pmin()
    rho0 = random_rho0()
    q = int(rng.choice(primos_1e6))
    ra, rb = teste_inteiro(pmin, rho0, q), teste_inteiro_fracoes(pmin, rho0, q)
    if ra != rb:
        n_div += 1
        if n_div <= 3:
            print("divergencia:", pmin, rho0, q, ra, rb)
check(n_div == 0, f"teste inteiro divergiu {n_div}x em 4000")
# exaustivo pequeno
n2 = 0
for q in primes_upto(60):
    if q < 5:
        continue
    for m in range(2, 80):
        for n in range(m + 1, 2 * m):
            rho0 = Fraction(n, m)
            pmin = random_pmin()
            if teste_inteiro(pmin, rho0, q) != teste_inteiro_fracoes(pmin, rho0, q):
                n2 += 1
check(n2 == 0, f"teste inteiro divergiu {n2}x no exaustivo")

print(f"test_nucleo: {'OK' if not falhas else f'{len(falhas)} FALHAS'}")
sys.exit(1 if falhas else 0)
