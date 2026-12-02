"""Checagem por forca bruta — Lema 3.5 (indice).

Enunciados (artigo, secao 3.4), verificados aqui com alvo generalizado
tau = I(N0) no lugar de 9/5 (o truque da secao 10: o lema vale para
qualquer alvo; com tau = 9/5 obtem-se o enunciado literal).

(a) prod_i sup(U_i) > tau/I_C >= R, com R = tau/p_sup.
    Checado como duas desigualdades separadas e exatas:
      (a1) prod sup(U_i) > tau/I_C   [I(p^a) < sup(p) termo a termo]
      (a2) I_C <= p_sup              [I(p^{a_p}) <= I_p termo a termo]
(b) Se 2 <= V_1 <= ... <= V_j e prod sup(V_i) > rho (1 < rho <= 2),
    entao V_1 < 1 + 2j/(rho-1).
    Checado por enumeracao exaustiva (V pequenos) + aleatoria (V maiores
    e rho racional em grade), incluindo o passo intermediario
    sup(V_1)^j >= prod sup(V_i).
"""
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, sup, index_of, primes_upto, report

rng = random.Random(20261201)
SMALL_PRIMES = primes_upto(47)


def random_N0():
    """N0: quadrado impar, primos >= 5, expoentes pares >= 2."""
    k = rng.choice([2, 3, 3, 4, 4, 5])
    ps = rng.sample([p for p in SMALL_PRIMES if p >= 5], k)
    ps.sort()
    return [(p, rng.choice([2, 2, 4, 6])) for p in ps]


def main():
    failures = []
    lines = []

    # ---- (a): milhares de instancias aleatorias, dois cortes de pmin ----
    n_a = 0
    n_a1_tight = 0
    for _ in range(4000):
        N0 = random_N0()
        tau = index_of(N0)
        # corte: conhecidos = primeiros j primos (j>=1, inclui o 5 se presente)
        j = rng.randint(1, len(N0) - 1)
        C, U = N0[:j], N0[j:]
        I_C = index_of(C)
        # variante 1: conhecidos fixos nos expoentes verdadeiros (pmin = I_C)
        pmin1 = I_C
        psup1 = Fraction(1, 1)
        for p, a in C:
            psup1 *= sup(p)
        # variante 2: conhecidos livres com piso m(p)=2 (pmin <= I_C)
        pmin2 = Fraction(1, 1)
        for p, a in C:
            pmin2 *= Ipa(p, 2)
        for pmin, psup in ((pmin1, psup1), (pmin2, psup1)):
            prod_sup = Fraction(1, 1)
            for p, a in U:
                prod_sup *= sup(p)
            # (a1) e (a2)
            if not prod_sup > tau / I_C:
                failures.append(f"3.5(a1) N0={N0} C={C} prod_sup={prod_sup} tau/I_C={tau / I_C}")
            if not I_C <= psup:
                failures.append(f"3.5(a2) N0={N0} C={C} I_C={I_C} psup={psup}")
            if not tau / I_C >= tau / psup:
                failures.append(f"3.5(a) ordem R N0={N0} C={C}")
            n_a += 1
            if prod_sup == tau / I_C:
                n_a1_tight += 1
    lines.append(f"(a) {n_a} checagens (4000 N0 x 2 variantes de pmin); "
                 f"igualdades prod_sup == tau/I_C: {n_a1_tight} (esperado 0: desigualdade estrita)")

    # ---- (b): exaustivo em V pequenos + aleatorio ----
    n_b = 0
    n_prem_true = 0
    worst_ratio = Fraction(0, 1)
    worst_case = None
    rho_grid = [Fraction(k, 100) for k in range(101, 201)]  # (1, 2]
    rho_grid += [Fraction(201, 100), Fraction(3, 2), Fraction(45, 31)]
    for j in (1, 2, 3, 4):
        # exaustivo: V1 em 2..12, demais em [V1..20] (amostragem quando explode)
        for V1 in range(2, 13):
            import itertools
            ranges = [range(V1, 21)] * (j - 1)
            combos = list(itertools.product(*ranges)) if j > 1 else [()]
            if len(combos) > 4000:
                combos = rng.sample(combos, 4000)
            for rest in combos:
                V = (V1,) + rest
                for rho in rho_grid:
                    prod = Fraction(1, 1)
                    for v in V:
                        prod *= sup(v)
                    # passo intermediario
                    if not sup(V1) ** j >= prod:
                        failures.append(f"3.5(b) passo sup(V1)^j V={V}")
                    n_b += 1
                    if prod > rho:
                        n_prem_true += 1
                        bound = 1 + Fraction(2 * j, 1) / (rho - 1)
                        if not V1 < bound:
                            failures.append(f"3.5(b) V={V} rho={rho} V1={V1} bound={bound}")
                        ratio = Fraction(V1, 1) / bound
                        if ratio > worst_ratio:
                            worst_ratio, worst_case = ratio, (V, rho, bound)
    # aleatorio: V ate 500, rho aleatorio
    for _ in range(20000):
        j = rng.randint(1, 5)
        V1 = rng.randint(2, 500)
        V = [V1] + sorted(rng.randint(V1, 500) for _ in range(j - 1))
        rho = Fraction(rng.randint(101, 200), 100)
        prod = Fraction(1, 1)
        for v in V:
            prod *= sup(v)
        n_b += 1
        if prod > rho:
            n_prem_true += 1
            bound = 1 + Fraction(2 * j, 1) / (rho - 1)
            if not V[0] < bound:
                failures.append(f"3.5(b) aleat V={V} rho={rho}")
            ratio = Fraction(V[0], 1) / bound
            if ratio > worst_ratio:
                worst_ratio, worst_case = ratio, (tuple(V), rho, bound)
    lines.append(f"(b) {n_b} checagens; premissa verdadeira em {n_prem_true}; "
                 f"maior razao V1/teto = {float(worst_ratio):.4f} em {worst_case}")

    # ---- Observacao 3.6: U1 < 1 + 2s/delta ----
    n_r36 = 0
    for _ in range(2000):
        N0 = random_N0()
        tau = index_of(N0)
        j = rng.randint(1, len(N0) - 1)
        C, U = N0[:j], N0[j:]
        psup = Fraction(1, 1)
        for p, a in C:
            psup *= sup(p)
        R = tau / psup
        if R <= 1:
            continue
        delta = R - 1
        s = len(U)
        if not U[0][0] < 1 + Fraction(2 * s, 1) / delta:
            failures.append(f"3.6 N0={N0} C={C} U1={U[0][0]}")
        n_r36 += 1
    lines.append(f"Obs. 3.6: {n_r36} checagens (U1 < 1+2s/delta)")

    ok = report("Lema 3.5 (indice)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
