#!/usr/bin/env python3
"""Roda o lado (b) do no residual com registro de progresso.

Uso: python3 rodar_b_instrumentado.py
Imprime cada no `certifica` que levar > 3s e, no fim, o resumo
completo (contagens, amigos, recusas). E a mesma conta de
rodar_residual.py --lado b, so com log de progresso.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import cert as C
from nucleo import No
from cert import Estatisticas

orig = C.certifica


def wrap(no, est):
    t0 = time.time()
    r = orig(no, est)
    dt = time.time() - t0
    if dt > 3:
        print(f"LENTO {dt:.1f}s: {no}", flush=True)
    return r


import cert
cert.certifica = wrap

C2 = [5, 7, 11, 13, 31, 97, 52361]
B = 102507528
no = No(C2, 3, {5: 2}, {p: 2 for p in C2}, B, None)
est = Estatisticas()
t0 = time.time()
cert.certifica(no, est)
print(f"lado (b) TOTAL {time.time() - t0:.1f}s", flush=True)
for k, v in est.resumo().items():
    print(f"   {k}: {v}")
print(f"   amigos: {est.amigos}")
print(f"   recusas: {est.recusas}")
