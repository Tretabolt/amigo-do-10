#!/usr/bin/env python3
"""Investigacao da recusa da familia (Etapa 1).

Reproduz a recusa "5.5(i) nao disparou apos aprofundar" com
instrumentacao: para cada folha aprofundada registra p_min, p_sup,
v = p_min*I(hi^2) e o deficit exato (9/5 - v). Tambem calcula a
margem teorica mu = p_sup*I((B-1)^2) - 9/5 para cada setimo primo.

Leve: cada no leva segundos. Nao toca na corrida do lado (b).
"""
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import No, I_B2, TARGET
import cert
from cert import Estatisticas, certifica

B_RES = 102507528
FAMILIA = [52361, 52363, 52369, 52379, 52387, 52391, 52433]


def margem_teorica(q7):
    """Margem exata mu = p_sup*I((B-1)^2) - 9/5 para o no (C, s=3)
    com setimo primo q7, usando o B proprio do no. Se mu <= 0, o
    kill 5.5(i) e IMPOSSIVEL mesmo com aprofundamento perfeito
    (p_min <= p_sup sempre); se mu > 0, e possivel desde que o gap
    do aprofundamento seja menor que mu."""
    C = [5, 7, 11, 13, 31, 97, q7]
    no = No(C, 3, {5: 2}, {p: 2 for p in C}, 52361, B_RES - 1)
    B = no.B_min()
    psup = no.p_sup()
    delta = no.delta()
    T = no.T()
    hi = B - 1
    mu = psup * I_B2(hi) - TARGET
    x = Fraction(1, 1) / delta  # 1/delta; frac(x) decide a folga
    frac_x = x - int(x)
    return {
        "q7": q7, "B": B, "hi": hi, "p_sup": psup, "delta": delta,
        "T": T, "mu": mu, "mu_float": float(mu),
        "frac_1_sobre_delta": frac_x,
        # margem com o hi do residual (102507527) para comparacao
        "mu_hi_residual": psup * I_B2(B_RES - 1) - TARGET,
    }


def main():
    print("=== Probe 1: margem teorica mu = p_sup*I((B-1)^2) - 9/5 ===")
    for q7 in FAMILIA:
        m = margem_teorica(q7)
        print(f"q7={m['q7']}  B={m['B']}  delta={float(m['delta']):.6e}  "
              f"T={m['T']}  mu={m['mu_float']:.6e}  "
              f"frac(1/delta)={float(m['frac_1_sobre_delta']):.6f}  "
              f"mu_hi_res={float(m['mu_hi_residual']):.6e}")
        print(f"    mu exato: {m['mu']}")

    print()
    print("=== Probe 2: reproducao instrumentada do lado (a) ===")
    registros = []
    orig_aprofundar = cert.aprofundar

    def aprofundar_spy(no, est, ao_deep):
        def wrapped(nd):
            hs = []
            if nd.hi is not None:
                hs.append(nd.hi)
            if nd.restricao is not None:
                hs.append(nd.restricao[0])
            hi = min(hs) if hs else None
            if hi is not None and nd.s >= 1:
                v = nd.p_min() * I_B2(hi)
                registros.append({
                    "C": list(nd.C), "s": nd.s,
                    "fixos": dict(nd.fixos), "minimos": dict(nd.minimos),
                    "lo": nd.lo, "hi": hi,
                    "p_min": nd.p_min(), "p_sup": nd.p_sup(),
                    "gap": nd.p_sup() / nd.p_min() - 1,
                    "v": v, "deficit": TARGET - v,
                })
            ao_deep(nd)
        return orig_aprofundar(no, est, wrapped)

    cert.aprofundar = aprofundar_spy
    try:
        for q7 in [52361, 52363, 52433]:
            C = [5, 7, 11, 13, 31, 97, q7]
            no = No(C, 3, {5: 2}, {p: 2 for p in C}, 52361, B_RES - 1)
            est = Estatisticas()
            registros.clear()
            t0 = time.time()
            certifica(no, est)
            dt = time.time() - t0
            r = est.resumo()
            print(f"--- q7={q7} ({dt:.1f}s) amigos={est.amigos} "
                  f"recusas={est.recusas} nos={r['nos']} "
                  f"mortos_sup={r['mortos_sup']} mortos_55i={r['mortos_55i']} "
                  f"mortos_fecho={r['mortos_fecho']} aprofundamentos={r['aprofundamentos']}")
            # folhas aprofundadas onde 5.5(i) NAO disparou: deficit > 0
            # (com s>=2, deficit == 0 tambem mata; deficit < 0 = matou)
            nao_disparou = [g for g in registros if g["deficit"] > 0]
            print(f"    folhas aprofundadas registradas: {len(registros)}; "
                  f"com deficit>0 (5.5(i) nao disparou): {len(nao_disparou)}")
            for g in nao_disparou:
                print(f"    NAO-DISPAROU C={g['C']} s={g['s']} "
                      f"fixos={g['fixos']} lo={g['lo']} hi={g['hi']}")
                print(f"      p_min={float(g['p_min']):.17f} "
                      f"p_sup={float(g['p_sup']):.17f} "
                      f"gap={float(g['gap']):.3e} "
                      f"v={float(g['v']):.17f} deficit={float(g['deficit']):.3e}")
                print(f"      deficit exato: {g['deficit']}")
    finally:
        cert.aprofundar = orig_aprofundar


if __name__ == "__main__":
    main()
