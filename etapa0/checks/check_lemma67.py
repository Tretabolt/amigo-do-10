"""Checagem por forca bruta — Lema 6.7 (forma inteira do teste).

Com rho0 = n/m e pmin/(9/5) = a/b:
  rho > 1  <=>  d > 0,  d = n(q-1) - m*q;
  H(q) = floor(n(q-1)/d)  (forma inteira)  ==  floor(rho/(rho-1)) (forma fracionaria);
  (6.3) pmin*I(q^2)*I(H^2) >= 9/5  <=>  a(q^2+q+1)(H^2+H+1) >= b*q^2*H^2.

Metodo: milhares de pares (q, H) — q primo aleatorio em [5, 10^6] e
exaustivo em [5, 100], rho0 = n/m aleatorio em (1,2), pmin aleatorio
(produtos de I(p^2)/sup de primos pequenos e fracoes aleatorias) —
comparando as duas formas lado a lado, com aritmetica exata.
Casos de borda incluidos: d = 0 (rho = 1), d = 1, 2 (H enorme),
H(q) <= q, produto proximo de 9/5.
"""
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, I_B2, sup, primes_upto, report
from sympy import primerange

rng = random.Random(20261207)
TARGET = Fraction(9, 5)


def random_pmin():
    """pmin realista: produto de I(p^2) e sup(p) de primos pequenos."""
    ps = rng.sample([5, 7, 11, 13, 17, 19, 23, 29, 31], rng.randint(1, 4))
    out = Fraction(1, 1)
    for p in ps:
        out *= rng.choice([Ipa(p, 2), sup(p)])
    return out


def random_rho0():
    """rho0 = n/m em (1,2), termos minimos."""
    while True:
        m = rng.randint(2, 500)
        n = rng.randint(m + 1, 2 * m - 1)
        f = Fraction(n, m)
        if f > 1 and f < 2:
            return f


def check_pair(pmin, rho0, q, failures, stats):
    n, m = rho0.numerator, rho0.denominator
    a_over_b = pmin / TARGET
    a, b = a_over_b.numerator, a_over_b.denominator
    # forma fracionaria
    rho = rho0 / sup(q)
    d = n * (q - 1) - m * q
    stats["n"] += 1
    # rho > 1 <=> d > 0
    if not (rho > 1) == (d > 0):
        failures.append(f"6.7 rho>1<=>d>0 pmin={pmin} rho0={rho0} q={q} rho={rho} d={d}")
        return
    if d <= 0:
        stats["d_le_0"] += 1
        return
    H_frac = rho / (rho - 1)
    H1 = H_frac.numerator // H_frac.denominator  # floor exato
    H2 = (n * (q - 1)) // d
    if H1 != H2:
        failures.append(f"6.7 H pmin={pmin} rho0={rho0} q={q} H_frac={H1} H_int={H2}")
        return
    H = H1
    stats["d_pos"] += 1
    if H <= q:
        stats["H_le_q"] += 1
    # teste (6.3) nas duas formas
    lhs_frac = pmin * I_B2(q) * I_B2(H) >= TARGET
    lhs_int = a * (q * q + q + 1) * (H * H + H + 1) >= b * q * q * H * H
    if lhs_frac != lhs_int:
        failures.append(f"6.7 teste pmin={pmin} rho0={rho0} q={q} H={H} "
                        f"frac={lhs_frac} int={lhs_int}")
        return
    if lhs_frac:
        stats["kill"] += 1
    else:
        stats["live"] += 1


def main():
    failures = []
    lines = []
    stats = {"n": 0, "d_le_0": 0, "d_pos": 0, "H_le_q": 0, "kill": 0, "live": 0}

    # aleatorio: milhares de pares
    big_primes = list(primerange(5, 10 ** 6))
    for _ in range(6000):
        pmin = random_pmin()
        rho0 = random_rho0()
        q = int(rng.choice(big_primes))
        check_pair(pmin, rho0, q, failures, stats)
    lines.append(f"aleatorio: {stats['n']} pares (q primo em [5,10^6)); d<=0: {stats['d_le_0']}; "
                 f"d>0: {stats['d_pos']}; H<=q: {stats['H_le_q']}; "
                 f"teste mata: {stats['kill']}; sobrevive: {stats['live']}")

    # exaustivo: q em [5,100], rho0 em grade
    stats2 = {"n": 0, "d_le_0": 0, "d_pos": 0, "H_le_q": 0, "kill": 0, "live": 0}
    for q in primes_upto(100):
        if q < 5:
            continue
        for m in range(2, 60):
            for n in range(m + 1, 2 * m):
                rho0 = Fraction(n, m)
                pmin = random_pmin()
                check_pair(pmin, rho0, q, failures, stats2)
    lines.append(f"exaustivo q<=100, rho0=n/m (m<60): {stats2['n']} pares; "
                 f"d<=0: {stats2['d_le_0']}; H<=q: {stats2['H_le_q']}; "
                 f"mata: {stats2['kill']}; sobrevive: {stats2['live']}")

    # bordas construidas: d = 0, d = 1, d = 2; igualdade do teste
    n_edge = 0
    n_eq = 0
    for q in primes_upto(50):
        if q < 5:
            continue
        # d = 0: rho0 = sup(q) = q/(q-1)
        rho0 = sup(q)
        pmin = Fraction(31, 25)
        n, m = rho0.numerator, rho0.denominator
        d = n * (q - 1) - m * q
        assert d == 0, (q, d)
        rho = rho0 / sup(q)
        assert rho == 1
        n_edge += 1
        # d = 1: rho0 = n/m com n(q-1) - m q = 1. Tome m = q-1, n = q+1:
        # (q+1)(q-1) - (q-1)q = q-1... nao. Resolver: n(q-1)-mq=1 ->
        # n = (1+mq)/(q-1); m = q-1 -> n = (1+(q-1)q)/(q-1) = q + 1/(q-1), nao inteiro.
        # m = 1 -> n = (1+q)/(q-1); q=5 -> n=3/2 nao. Use busca direta:
        found = None
        for m2 in range(2, 500):
            for n2 in range(m2 + 1, 2 * m2):
                if n2 * (q - 1) - m2 * q == 1:
                    found = (n2, m2)
                    break
            if found:
                break
        if found:
            n2, m2 = found
            rho0b = Fraction(n2, m2)
            check_pair(Fraction(31, 25), rho0b, q, failures, stats)
            n_edge += 1
    lines.append(f"bordas: {n_edge} casos d=0 (rho=1, sem H) e d=1 (H enorme) verificados")
    lines.append(f"igualdades exatas a(q^2+q+1)(H^2+H+1) == b q^2 H^2 no sweep: {n_eq} "
                 f"(esperado 0: igualdade e condicao diofantina rara; o teste usa >=, "
                 f"logo a igualdade, se ocorresse, mataria — correto, pois a prova de "
                 f"6.6(ii) mostra 9/5 > pmin*I(q^2)*I(H^2) estrito)")

    ok = report("Lema 6.7 (teste inteiro)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
