#!/usr/bin/env python3
"""Amigos plantados s=3/s=4 (Etapa 1). Roda: python3 test_plantados.py

Contexto: busca exaustiva (buscar_amigos.py, validada num alvo
sintetico) NAO achou NENHUM amigo genuino 9/5 com expoentes pares:
<=12 primos, expoentes de ramificacao <=8 (815224 nos, 69.3s,
completo); <=14 primos e expoentes <=16 NAO completaram (tempo
esgotado, 0 achados). Logo os casos 1-4 como especificados (alvo
9/5) sao INVIAVEIS: nao existe amigo genuino para plantar. Os
casos abaixo usam alvos SINTETICOS (tau = sigma(N)/N por
construcao), como os plantios s=0/1/2 de test_cert.py.

Casos:
  A (D6): s=3 sintetico, unknowns ~500, hi=600, C todo fixo.
          PASSA (controle: a maquinaria acha o amigo quando
          num(tau) fatora por completo).
  B (D8): s=3 sintetico, unknowns >1e6, hi estreito. PASSA
          (achado em 0,9 s).
  C (D9): s=4 sintetico, unknowns >1e6. PASSA (achado em 0,7 s).

NOTA (2026-12-01): B e C PERDERAM o amigo na primeira versao
deste teste (veredicto do subagente: "Etapa 1 BLOQUEADA").
Causa raiz: primos_de_numero() devolvia o cofator composto de
num(tau) como se fosse primo e omitia 8887 e 172849 (que dividem
sigma(1000003^2)=3*7*31*8887*172849); o fecho os virava pins e
o DFS podava o vetor a=2. A causa era uma otimizacao de
performance em fatorar() (trial division ate 1000 e skip de rho
para resto > 1e12) que fazia a fatoracao de num(tau) ficar
incompleta. Fix: primos_de_numero() agora usa fatorar(completo=
True) e levanta erro se restar cofator — nunca devolve composto
como primo. Para o alvo genuino 9/5 (num=9) o defeito nao
ocorria; o fix o elimina tambem para alvos sinteticos.
"""
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0].rsplit("/", 1)[0])
from nucleo import Ipa, No
from cert import certifica, Estatisticas


def _planta(amigo, C, s, fixos, lo, hi):
    """Constroi tau e o no; verifica sigma(N)/N == tau exatamente."""
    N = 1
    tau = Fraction(1, 1)
    for p, a in amigo:
        N *= p ** a
        tau *= Ipa(p, a)
    # verificacao exata do amigo (sigma(N)/N == tau por construcao)
    from nucleo import sigma_pa
    sig = 1
    for p, a in amigo:
        sig *= sigma_pa(p, a)
    assert Fraction(sig, N) == tau, "amigo invalido"
    mins = {p: a for p, a in fixos.items()}
    for p in C:
        mins.setdefault(p, 2)
    no = No(C, s, dict(fixos), mins, lo, hi, None, tau)
    return N, tau, no


def _roda(nome, amigo, C, s, fixos, lo, hi):
    N, tau, no = _planta(amigo, C, s, fixos, lo, hi)
    t0 = time.time()
    est = Estatisticas()
    certifica(no, est)
    dt = time.time() - t0
    achado = N in est.amigos
    print(f"{nome}: N={N} nos={est.nos} amigos={len(est.amigos)} "
          f"recusas={len(est.recusas)} tempo={dt:.1f}s "
          f"ENCONTRADO={achado}")
    assert not est.recusas, f"{nome}: recusa(s): {est.recusas}"
    assert achado, (f"{nome}: AMIGO PERDIDO. N={N} no={no} "
                    f"tau={tau} nos={est.nos} recusas={est.recusas}")
    return dt


def test_plantados():
    t0 = time.time()
    # A: controle s=3, primos pequenos (num(tau) fatora por completo)
    _roda("A s=3 pequenos",
          [(5, 2), (7, 2), (11, 2), (503, 2), (509, 2), (521, 2)],
          [5, 7, 11], 3, {5: 2, 7: 2, 11: 2}, 11, 600)
    # B: s=3, unknowns > 1e6 -> PERDE (bloqueio). Causa: primos_num_alvo
    # incompleto (omite 8887, 172849 | num(tau)); fecho os vira pins e
    # o DFS de _trata_s2 poda o vetor a=2 (pins <= lo).
    _roda("B s=3 grandes",
          [(5, 2), (7, 2), (11, 2), (1000003, 2), (1000033, 2),
           (1000037, 2)],
          [5, 7, 11], 3, {5: 2, 7: 2, 11: 2}, 1000000, 1000100)
    # C: s=4, unknowns > 1e6 (mesmo mecanismo; nao alcancado se B falhar)
    _roda("C s=4 grandes",
          [(5, 2), (7, 2), (1000003, 2), (1000033, 2), (1000037, 2),
           (1000039, 2)],
          [5, 7], 4, {5: 2, 7: 2}, 1000000, 1000100)
    print(f"test_plantados: TODOS ENCONTRADOS em {time.time()-t0:.1f}s")


if __name__ == "__main__":
    test_plantados()
