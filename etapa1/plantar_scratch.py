#!/usr/bin/env python3
"""Rascunho: plantios sinteticos s=3/s=4 (padrao test_cert.py).
Constroi N (primos + expoentes pares), tau = prod I(p^a),
monta o no e roda o certifier. Imprime: encontrado? recusas? tempo.
"""
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import No, Ipa, is_prime
from cert import certifica, Estatisticas
from fecho import fecho_fixos


def tau_de(amigo):
    t = Fraction(1, 1)
    for p, a in amigo:
        t *= Ipa(p, a)
    return t


def verifica(amigo):
    # sigma(N)/N == tau por construcao; verifica com Fractions
    N = 1
    for p, a in amigo:
        N *= p ** a
    from nucleo import sigma_pa
    sig = 1
    for p, a in amigo:
        sig *= sigma_pa(p, a)
    assert Fraction(sig, N) == tau_de(amigo)
    return N


def roda(rotulo, amigo, C, s, fixos, lo, hi=None):
    N = verifica(amigo)
    tau = tau_de(amigo)
    minimos = {p: dict(amigo)[p] for p in C}
    # piso 2 para os livres (o no usa o piso do amigo se fixo)
    for p in C:
        if p not in fixos:
            minimos[p] = 2
    no = No(C, s, fixos, minimos, lo, hi, None, alvo=tau)
    print(f"== {rotulo} ==")
    print(f"   N={N} tau={float(tau):.6f} no={no}")
    print(f"   fecho: {fecho_fixos(no)}")
    print(f"   p_sup={float(no.p_sup()):.6f} R={float(no.R()):.6f} "
          f"T={no.T()} B_min={no.B_min()}")
    est = Estatisticas()
    t0 = time.time()
    certifica(no, est)
    dt = time.time() - t0
    print(f"   tempo={dt:.1f}s nos={est.nos} amigos={est.amigos} "
          f"recusas={len(est.recusas)}")
    for r in est.recusas[:5]:
        print(f"   recusa: {r}")
    print(f"   ENCONTRADO: {N in est.amigos}  RECUSAS: {len(est.recusas)}")
    return est, N


if __name__ == "__main__":
    qual = sys.argv[1] if len(sys.argv) > 1 else "D1"
    if qual == "D1":
        # s=3, C=[5,7,11], fixos={5:2}, unknowns ~500, no do topo
        amigo = [(5, 2), (7, 2), (11, 2), (503, 2), (509, 2), (521, 2)]
        roda("D1 s=3 topo", amigo, [5, 7, 11], 3, {5: 2}, 11)
    elif qual == "D2":
        # s=3, mesmo amigo, no lado (c) direto (lo=452)
        amigo = [(5, 2), (7, 2), (11, 2), (503, 2), (509, 2), (521, 2)]
        roda("D2 s=3 lado(c)", amigo, [5, 7, 11], 3, {5: 2}, 452)
    elif qual == "D3":
        # s=4, C=[5,7], fixos={5:2}, unknowns ~500
        amigo = [(5, 2), (7, 2), (503, 2), (509, 2), (521, 2), (523, 2)]
        roda("D3 s=4 topo", amigo, [5, 7], 4, {5: 2}, 7)
    elif qual == "D4":
        # s=3, unknowns grandes > 1e6, C=[5,7,11] com expoentes altos
        # em C para R>1 (C-part perto de p_sup)
        amigo = [(5, 2), (7, 8), (11, 6), (1000003, 2), (1000033, 2),
                 (1000037, 2)]
        roda("D4 s=3 grandes", amigo, [5, 7, 11], 3, {5: 2}, 11)
    elif qual == "D6":
        # s=3, hi fixado, C todo fixo -> enumeracao direta (sem banda)
        amigo = [(5, 2), (7, 2), (11, 2), (503, 2), (509, 2), (521, 2)]
        roda("D6 s=3 hi+fixo", amigo, [5, 7, 11], 3,
             {5: 2, 7: 2, 11: 2}, 11, hi=600)
    elif qual == "D7":
        # s=4, hi fixado, C todo fixo -> enumeracao direta aninhada
        amigo = [(5, 2), (7, 2), (503, 2), (509, 2), (521, 2), (523, 2)]
        roda("D7 s=4 hi+fixo", amigo, [5, 7], 4,
             {5: 2, 7: 2}, 7, hi=600)
    elif qual == "D8":
        # s=3, unknowns > 1e6, hi estreito -> enumeracao direta
        amigo = [(5, 2), (7, 2), (11, 2), (1000003, 2), (1000033, 2),
                 (1000037, 2)]
        for p, _ in amigo:
            assert is_prime(p), p
        roda("D8 s=3 grandes", amigo, [5, 7, 11], 3,
             {5: 2, 7: 2, 11: 2}, 1000000, hi=1000100)
    elif qual == "D9":
        # s=4, unknowns > 1e6, hi estreito
        amigo = [(5, 2), (7, 2), (1000003, 2), (1000033, 2),
                 (1000037, 2), (1000039, 2)]
        for p, _ in amigo:
            assert is_prime(p), p
        roda("D9 s=4 grandes", amigo, [5, 7], 4,
             {5: 2, 7: 2}, 1000000, hi=1000100)
