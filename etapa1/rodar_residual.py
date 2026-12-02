#!/usr/bin/env python3
"""Roda o no residual (Etapa 1).

Uso:
  python3 rodar_residual.py [--lado a|b] [--processos N]

O no residual: C = [5,7,11,13,31,97,52361], s = 3, fixos = {5: 2},
hi = None. O split do Bloco 7 (B = 102.507.528) divide em:
  lado (a): U_1 <= B-1  (hi = B-1) — o solitary10 ja fecha;
  lado (b): U_1 > B     (lo = B)   — a banda (o que faltava).
(B e par, logo nao ha o filho U_1 = B.)

Sem --lado, roda os dois e imprime as contagens de cada um.
Toda a aritmetica e exata (int/Fraction). Deterministico.
"""
import argparse
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import No
from cert import Estatisticas, certifica

C = [5, 7, 11, 13, 31, 97, 52361]
B = 102507528


def no_residual(lo=None, hi=None):
    return No(C, 3, {5: 2}, {p: 2 for p in C}, lo if lo is not None else 52361,
              hi)


def rodar(no, rotulo):
    est = Estatisticas()
    t0 = time.time()
    certifica(no, est)
    dt = time.time() - t0
    print(f"== {rotulo} ({dt:.1f}s) ==")
    print(f"   no: {no}")
    for k, v in est.resumo().items():
        print(f"   {k}: {v}")
    print(f"   amigos: {est.amigos}")
    print(f"   recusas: {est.recusas}")
    return est, dt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lado", choices=["a", "b"], default=None)
    ap.add_argument("--processos", type=int, default=1)
    args = ap.parse_args()
    if args.processos != 1:
        print("nota: --processos > 1 ainda nao implementado; "
              "rodando em 1 processo (a listagem e o gargalo e ja e "
              "rapida pelo pre-skip; ver relatorio).")
    total_t0 = time.time()
    if args.lado in (None, "a"):
        rodar(no_residual(hi=B - 1), "lado (a): U_1 <= B-1")
    if args.lado in (None, "b"):
        rodar(no_residual(lo=B), "lado (b): U_1 > B  (a banda)")
    print(f"tempo total: {time.time() - total_t0:.1f}s")


if __name__ == "__main__":
    main()
