"""Checagem por forca bruta — Lema 5.6 (ramo (c) com s = 2).

U1 < 1 + 4/delta =: L1 e U2 < 1 + m*U1 (<= 1 + m*L1), com R = n/m em
termos minimos, delta = R - 1, U1 > Bmin.

Metodo: enumerar nos pequenos (C com primos <= 31, expoentes {2,4},
p_sup < 9/5), enumerar pares de primos (U1, U2) com Bmin < U1 < U2 e
sup(U1)*sup(U2) > R (condicao necessaria do Lema 3.5(a) — sem ela nao ha
amigo possivel e o lema nao tem o que limitar), e verificar as cotas.
Tambem verifica o passo intermediario rho2 - 1 >= 1/(m*U1) e a cota
mais fraca usada pelo programa, U2 < 1 + 2*m*L1.
"""
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, sup, index_of, primes_upto, report

ALL_PRIMES = primes_upto(20000)


def main():
    failures = []
    lines = []
    n_nodes = 0
    n_pairs = 0
    worst_u1 = Fraction(0, 1)
    worst_u1_case = None
    worst_u2 = Fraction(0, 1)
    worst_u2_case = None
    worst_rho2 = None  # menor folga de rho2-1 >= 1/(m*U1)

    import itertools
    for k in (1, 2, 3):
        for ps in itertools.combinations([p for p in primes_upto(31) if p >= 5], k):
            if ps[0] != 5:
                continue
            for exps in itertools.product([2, 4], repeat=k):
                C = list(zip(ps, exps))
                psup = Fraction(1, 1)
                for p, a in C:
                    psup *= sup(p)
                if not psup < Fraction(9, 5):
                    continue
                R = Fraction(9, 5) / psup
                n, m = R.numerator, R.denominator
                delta = R - 1
                Bmin = 1 + (1 // delta)
                L1 = 1 + Fraction(4, 1) / delta
                n_nodes += 1
                u1_max = int(L1) + 2  # um pouco acima do teto, para pegar violacao
                for U1 in [p for p in ALL_PRIMES if Bmin < p <= u1_max]:
                    if not sup(U1) < R:
                        failures.append(f"5.6 U1>Bmin mas sup(U1)>=R C={C} U1={U1}")
                    rho2 = R / sup(U1)
                    if not rho2 > 1:
                        failures.append(f"5.6 rho2<=1 C={C} U1={U1}")
                        continue
                    # passo intermediario: rho2 - 1 >= 1/(m*U1)
                    if not rho2 - 1 >= Fraction(1, m * U1):
                        failures.append(f"5.6 rho2-1 C={C} U1={U1} rho2={rho2}")
                    gap = (rho2 - 1) - Fraction(1, m * U1)
                    if worst_rho2 is None or gap < worst_rho2[0]:
                        worst_rho2 = (gap, C, U1)
                    u2_cap = int(1 + 2 * m * L1)
                    for U2 in [p for p in ALL_PRIMES if U1 < p <= u2_cap]:
                        if not sup(U1) * sup(U2) > R:
                            continue
                        n_pairs += 1
                        if not U1 < L1:
                            failures.append(f"5.6 U1 C={C} U1={U1} L1={L1}")
                        if not U2 < 1 + m * U1:
                            failures.append(f"5.6 U2 C={C} U1={U1} U2={U2} 1+mU1={1 + m * U1}")
                        if not U2 < 1 + 2 * m * L1:
                            failures.append(f"5.6 U2 fraca C={C} U1={U1} U2={U2}")
                        r1 = Fraction(U1, 1) / L1
                        if r1 > worst_u1:
                            worst_u1, worst_u1_case = r1, (C, U1, L1)
                        r2 = Fraction(U2, 1) / (1 + m * U1)
                        if r2 > worst_u2:
                            worst_u2, worst_u2_case = r2, (C, U1, U2, 1 + m * U1)
    lines.append(f"{n_nodes} nos (s=2, p_sup<9/5); {n_pairs} pares (U1,U2) com "
                 f"sup(U1)sup(U2)>R e Bmin<U1")
    lines.append(f"maior razao U1/L1 = {float(worst_u1):.4f} em {worst_u1_case}")
    lines.append(f"maior razao U2/(1+mU1) = {float(worst_u2):.4f} em {worst_u2_case}")
    lines.append(f"menor folga de rho2-1 >= 1/(mU1): {worst_rho2}")

    ok = report("Lema 5.6 (s=2)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
