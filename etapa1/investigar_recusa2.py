#!/usr/bin/env python3
"""Investigacao da recusa da familia — sonda 2.

A. filho_a standalone (hi = B_proprio - 1): fecha com 0 recusas?
B. taxa de morte do teste inteiro no intervalo do filho_c
   (só o teste, sem filhos s=2) — para projetar o custo da rota
   de banda.
C. no truncado (lo = B, hi = B + 100000): reproduz a recusa no
   codigo atual (pre-fix)?
"""
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import (No, I_B2, TARGET, primos_no_intervalo, is_prime,
                    teste_inteiro)
import cert
from cert import Estatisticas, certifica, aprofundar

B_RES = 102507528


def no_base(q7):
    C = [5, 7, 11, 13, 31, 97, q7]
    return No(C, 3, {5: 2}, {p: 2 for p in C}, 52361, B_RES - 1)


def main():
    print("=== A. filho_a standalone (hi = B_proprio - 1) ===")
    for q7 in [52363, 52433]:
        base = no_base(q7)
        B = base.B_min()
        no_a = No(base.C, 3, {5: 2}, {p: 2 for p in base.C}, 52361, B - 1)
        print(f"q7={q7}: B_proprio={B} (primo? {is_prime(B)})")
        est = Estatisticas()
        t0 = time.time()
        certifica(no_a, est)
        print(f"  filho_a ({time.time()-t0:.1f}s): amigos={est.amigos} "
              f"recusas={est.recusas} nos={est.resumo()['nos']} "
              f"mortos_55i={est.resumo()['mortos_55i']}")

    print()
    print("=== B. taxa de morte do teste inteiro no intervalo do filho_c ===")
    for q7 in [52363, 52433]:
        base = no_base(q7)
        B = base.B_min()
        filho_c = No(base.C, 3, {5: 2}, {p: 2 for p in base.C}, B, B_RES - 1)
        folha = {}

        def captura(nd):
            folha["no"] = nd

        t0 = time.time()
        aprofundar(filho_c, Estatisticas(), captura)
        nd = folha["no"]
        R_estrela = nd.R_estrela()
        h = nd.h_saturacao(R_estrela)
        h_list = min(h, B_RES - 1)
        print(f"q7={q7}: filho_c lo={B} hi={B_RES-1} p_min_deep={float(nd.p_min()):.17f} "
              f"R*={float(R_estrela):.17f} h={h} h_list={h_list} "
              f"(aprofundar {time.time()-t0:.1f}s)")
        t0 = time.time()
        primos = primos_no_intervalo(B, h_list)
        cont = {"morto": 0, "sobrevive": 0, "livre": 0, "vazio": 0}
        pmin = nd.p_min()
        for q in primos:
            if q in base.C:
                continue
            res, _H = teste_inteiro(pmin, R_estrela, q, TARGET)
            cont[res] += 1
        dt = time.time() - t0
        tot = sum(cont.values())
        print(f"  primos no intervalo: {len(primos)} ({dt:.1f}s so o teste); "
              f"morto={cont['morto']} ({100*cont['morto']/max(tot,1):.2f}%) "
              f"sobrevive={cont['sobrevive']} livre={cont['livre']} vazio={cont['vazio']}")
        print(f"  projecao filhos s=2: {cont['sobrevive'] + cont['livre']} "
              f"a ~0,11s cada = ~{(cont['sobrevive']+cont['livre'])*0.11/60:.1f} min (1 nucleo)")

    print()
    print("=== C. no truncado (lo=B, hi=B+100000) — reproduz a recusa? ===")
    for q7 in [52363, 52433]:
        base = no_base(q7)
        B = base.B_min()
        hi_t = B + 100000
        no_t = No(base.C, 3, {5: 2}, {p: 2 for p in base.C}, B, hi_t)
        mu_t = base.p_sup() * I_B2(hi_t) - TARGET
        print(f"q7={q7}: B={B} hi_trunc={hi_t} "
              f"p_sup*I(hi^2)-9/5 = {float(mu_t):.3e} "
              f"(<=0 ? 5.5(i) nunca dispara: {mu_t <= 0})")
        est = Estatisticas()
        t0 = time.time()
        certifica(no_t, est)
        print(f"  truncado ({time.time()-t0:.1f}s): amigos={est.amigos} "
              f"recusas={est.recusas}")


if __name__ == "__main__":
    main()
