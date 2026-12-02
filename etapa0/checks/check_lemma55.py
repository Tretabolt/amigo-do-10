"""Checagem por forca bruta — Lema 5.5 (regra hi).

(i)   pmin*I(h^2) <= tau, estrito se s >= 2; no vazio se pmin*I(h^2) > tau,
      ou = tau com s >= 2, ou h <= l. Checado com alvo generalizado
      tau = I(N0) (secao 10 do artigo), exaustivo em N0 pequenos.
(ii)  1a frase: se nenhum primo fixado ("pin") e <= h, o filho pode manter
      kappa = h. Checado por simulacao de todos os conjuntos de pins.
      2a frase: "se P contem todos os s desconhecidos, o filho e vazio".
      ESTA E A CHECAGEM QUE FALHA: contraexemplo concreto abaixo
      (N0 = 5^2 * 7^2, no C={5}, s=1, kappa=7, P={7}): o filho tem s'=0
      e CONTEM N0, logo nao e vazio. Ver provas-secao3-5.md: a leitura
      defensavel e so a incompatibilidade das condicoes; o correto e
      descartar kappa e decidir por busca exata (R2), nunca matar o no.
"""
import itertools
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, I_B2, index_of, primes_upto, report

SMALL = [p for p in primes_upto(31) if p >= 5]


def all_N0():
    """Todos os N0 com primos em SMALL, expoentes {2,4}, omega <= 4."""
    out = []
    for k in (1, 2, 3, 4):
        for ps in itertools.combinations(SMALL, k):
            for exps in itertools.product([2, 4], repeat=k):
                out.append(list(zip(ps, exps)))
    return out


def main():
    failures = []
    lines = []

    # ---- (i): exaustivo ----
    n_i = 0
    n_eq = 0
    eq_cases = []
    n_strict_ok = 0
    for N0 in all_N0():
        tau = index_of(N0)
        # cortes: conhecidos = prefixo (contem o 5 quando ele esta em N0)
        for j in range(1, len(N0)):
            C, U = N0[:j], N0[j:]
            if C[0][0] != 5:
                continue
            s = len(U)
            pmin = index_of(C)  # fixos nos expoentes verdadeiros
            U1 = U[0][0]
            for h in range(U1, 61):
                n_i += 1
                lhs = pmin * I_B2(h)
                if not lhs <= tau:
                    failures.append(f"5.5(i) N0={N0} C={C} h={h} pmin*I(h^2)={lhs} tau={tau}")
                if s >= 2:
                    if not lhs < tau:
                        failures.append(f"5.5(i) estrito N0={N0} C={C} h={h} lhs={lhs} tau={tau}")
                    else:
                        n_strict_ok += 1
                if lhs == tau:
                    n_eq += 1
                    eq_cases.append((N0, C, h, s))
    lines.append(f"(i) {n_i} checagens exaustivas (N0 x corte x h); "
                 f"estritas s>=2 confirmadas: {n_strict_ok}; "
                 f"igualdades pmin*I(h^2)==tau: {n_eq}")
    if eq_cases:
        lines.append(f"    igualdades: s=1 em {sum(1 for c in eq_cases if c[3]==1)}, "
                     f"s>=2 em {sum(1 for c in eq_cases if c[3]>=2)} "
                     f"(esperado: 0 com s>=2); ex.: {eq_cases[0]}")

    # ---- (i) monotonicidade I(U1^a1) >= I(h^2), exaustiva ----
    n_mono = 0
    for U1 in primes_upto(200):
        for a1 in (2, 4, 6, 8):
            for h in range(U1, 201):
                n_mono += 1
                if not Ipa(U1, a1) >= I_B2(h):
                    failures.append(f"5.5 mono U1={U1} a1={a1} h={h}")
    lines.append(f"(i) monotonicidade I(U1^a1)>=I(h^2): {n_mono} checagens")

    # ---- (ii) 1a frase: simulacao de pins ----
    n_pin = 0
    n_unlicensed_true = 0  # pin <= h mas nao e U1: manter seria verdade, mas sem licenca
    for N0 in all_N0():
        tau = index_of(N0)
        for j in range(1, len(N0)):
            C, U = N0[:j], N0[j:]
            if C[0][0] != 5:
                continue
            U1 = U[0][0]
            for h in range(U1, 40):
                uprimes = [p for p, a in U]
                for r in range(0, len(U) + 1):
                    for P in itertools.combinations(uprimes, r):
                        n_pin += 1
                        if all(p > h for p in P):
                            # licenciado: U1 nao fixado, continua menor desconhecido <= h
                            if U1 in P:
                                failures.append(f"5.5(ii) U1 fixado sem licenca N0={N0} P={P} h={h}")
                        else:
                            # ha pin <= h: sem licenca; se o pin nao e U1, manter
                            # ainda seria verdade (U1 continua desconhecido <= h)
                            if U1 not in P:
                                n_unlicensed_true += 1
    lines.append(f"(ii) 1a frase: {n_pin} conjuntos de pins simulados; "
                 f"casos em que manter kappa seria verdade mas sem licenca: {n_unlicensed_true} "
                 f"(condicao suficiente, nao necessaria)")

    # ---- (ii) 2a frase: CONTRAEXEMPLO (checagem que falha de proposito) ----
    # N0 = 5^2 * 7^2, tau = I(N0); no C={5}, s=1, kappa = h = 7 (U1 = 7 <= 7).
    # P = {7} contem todos os desconhecidos. O filho tem C'={5,7}, s'=0 e
    # CONTEM N0 (I(N0) = tau por construcao): logo o filho NAO e vazio.
    N0 = [(5, 2), (7, 2)]
    tau = index_of(N0)
    C, U = [(5, 2)], [(7, 2)]
    h, P = 7, (7,)
    child_contains_N0 = (tau == index_of([(5, 2), (7, 2)]))  # s'=0, busca exata acha N0
    lines.append("CONTRAEXEMPLO (ii) 2a frase: N0=5^2*7^2, no C={5}, s=1, kappa=h=7, "
                 f"P={{7}} contem todos os desconhecidos; filho s'=0 contem N0: {child_contains_N0}")
    if child_contains_N0:
        failures.append("5.5(ii) 2a frase FALSA como escrita: filho s'=0 contem N0=5^2*7^2 "
                        "(alvo generalizado tau=I(N0)); o correto e descartar kappa e "
                        "decidir por busca exata (R2), nunca matar o no por esta frase")

    ok = report("Lema 5.5 (hi)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
