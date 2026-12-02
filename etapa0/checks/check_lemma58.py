"""Checagem por forca bruta — Lema 5.8 (cadeia segura) + banda.

Se eta > 0, com 1+eta = (9/5)/(p_sup*sup(l+1)^(s-1)), entao todo
desconhecido e < 1 + 1/eta.

Metodo: como implicacao pura, enumerar (p_sup, l, s) com eta > 0 e
1+1/eta pequeno (<= ~300), enumerar tuplas de primos U_1<...<U_s em
(l, 1+1/eta+2] com prod sup(U_i) > R, e verificar que todos sao
< 1+1/eta. Tambem verifica que eta(l) e crescente em l e calcula
T_safe do no residual, com a contagem exata de primos da banda.
"""
import itertools
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, sup, primes_upto, report
from sympy import primepi

TARGET = Fraction(9, 5)


def eta_of(psup, l, s):
    return TARGET / (psup * sup(l + 1) ** (s - 1)) - 1


def main():
    failures = []
    lines = []

    # ---- enumeracao de tuplas ----
    n_nodes = 0
    n_tuples = 0
    n_prem = 0
    worst_ratio = Fraction(0, 1)
    worst_case = None
    base_Cs = [
        [(5, 2)], [(5, 2), (7, 2)], [(5, 2), (7, 2), (11, 2)],
        [(5, 2), (7, 2), (11, 2), (13, 2)], [(5, 4), (7, 2)],
        [(5, 2), (7, 4), (11, 2)], [(5, 2), (7, 2), (11, 2), (13, 2), (17, 2)],
    ]
    for C in base_Cs:
        psup = Fraction(1, 1)
        for p, a in C:
            psup *= sup(p)
        if not psup < TARGET:
            continue
        R = TARGET / psup
        for s in (3, 4):
            for l in range(5, 400):
                eta = eta_of(psup, l, s)
                if eta <= 0:
                    continue
                bound = 1 + Fraction(1, 1) / eta
                if bound > 300:
                    continue
                n_nodes += 1
                cap = int(bound) + 2
                cand = [p for p in primes_upto(cap) if p > l]
                for tup in itertools.combinations(cand, s):
                    n_tuples += 1
                    prod = Fraction(1, 1)
                    for u in tup:
                        prod *= sup(u)
                    if not prod > R:
                        continue
                    n_prem += 1
                    for u in tup:
                        if not u < bound:
                            failures.append(f"5.8 C={C} l={l} s={s} tup={tup} bound={bound}")
                        r = Fraction(u, 1) / bound
                        if r > worst_ratio:
                            worst_ratio, worst_case = r, (C, l, s, tup, bound)
    lines.append(f"{n_nodes} nos (eta>0, 1+1/eta<=300); {n_tuples} tuplas enumeradas; "
                 f"premissa prod>R verdadeira em {n_prem}")
    lines.append(f"maior razao U/(1+1/eta) = {float(worst_ratio):.4f} em {worst_case}")

    # ---- eta(l) crescente em l ----
    n_mono = 0
    for C in base_Cs:
        psup = Fraction(1, 1)
        for p, a in C:
            psup *= sup(p)
        for s in (3, 4):
            prev = None
            for l in range(5, 2000):
                e = eta_of(psup, l, s)
                if prev is not None and not e > prev:
                    failures.append(f"5.8 eta nao crescente C={C} s={s} l={l}")
                prev = e
                n_mono += 1
    lines.append(f"eta(l) estritamente crescente: {n_mono} passos verificados")

    # ---- T_safe e banda do no residual ----
    C_res = [5, 7, 11, 13, 31, 97, 52361]
    pmin = Ipa(5, 2)
    psup = Ipa(5, 2)
    for p in C_res[1:]:
        pmin *= Ipa(p, 2)
        psup *= sup(p)
    R = TARGET / psup
    delta = R - 1
    Bmin = 1 + (1 // delta)
    T = 1 + (2 * 3) // delta
    # T_safe: menor l com eta>0 (s=3)
    lo, hi = 2, 10 ** 12
    while lo < hi:
        mid = (lo + hi) // 2
        if eta_of(psup, mid, 3) > 0:
            hi = mid
        else:
            lo = mid + 1
    Tsafe = lo
    n_band = int(primepi(Tsafe) - primepi(Bmin))
    n_B_L1 = int(primepi(int(T)) - primepi(Bmin))
    lines.append(f"no residual: p_sup={psup} delta={float(delta):.3e} Bmin={Bmin} "
                 f"T=L1={T} T_safe={Tsafe}")
    lines.append(f"banda (Bmin,T_safe]: {n_band} primos; (Bmin,L1]: {n_B_L1} primos")
    # conferencia dos valores do plano
    assert Bmin == 102507528, Bmin
    assert int(T) == 615045164, int(T)
    lines.append("valores Bmin=102507528 e L1=615045164 conferem com o plano (secao 2)")

    ok = report("Lema 5.8 (cadeia segura)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
