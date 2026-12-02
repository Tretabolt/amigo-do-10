#!/usr/bin/env python3
"""Familia do no residual, lado (a) apenas (o lado (b) e a banda,
mesmo gargalo do no residual — ver relatorio)."""
import sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import No
from cert import Estatisticas, certifica
B = 102507528
FAMILIA = [
    ("52363", [5, 7, 11, 13, 31, 97, 52363]),
    ("52369", [5, 7, 11, 13, 31, 97, 52369]),
    ("52379", [5, 7, 11, 13, 31, 97, 52379]),
    ("52387", [5, 7, 11, 13, 31, 97, 52387]),
    ("52391", [5, 7, 11, 13, 31, 97, 52391]),
    ("52433", [5, 7, 11, 13, 31, 97, 52433]),
]
for rotulo, C in FAMILIA:
    no = No(C, 3, {5: 2}, {p: 2 for p in C}, 52361, B - 1)
    est = Estatisticas()
    t0 = time.time()
    certifica(no, est)
    dt = time.time() - t0
    r = est.resumo()
    print(f"== familia {rotulo} lado (a) ({dt:.1f}s) == amigos={est.amigos} recusas={est.recusas} nos={r['nos']} mortos_R1={r['mortos_R1']} mortos_sup={r['mortos_sup']} mortos_55i={r['mortos_55i']} mortos_hi={r['mortos_hi']} mortos_fecho={r['mortos_fecho']} pins={r['pins']} s1={r['s1_resolvidos']} s2_nos={r['s2_nos']}", flush=True)
print("familia lado (a): fim", flush=True)
