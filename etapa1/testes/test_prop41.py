#!/usr/bin/env python3
"""Testes da Prop. 4.1 e do teto (Etapa 1). Roda: python3 test_prop41.py

  * D1 forte: as 3 variantes erradas sao refutadas e o correto nunca
    falha (portado da Etapa 0).
  * O teto generalizado coincide com o do programa para alvo 9/5.
  * O teto nunca e violado por forca bruta em nos pequenos: para
    todo N (expoentes pares) com primos pequenos, a_r <= A.
"""
import itertools
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from nucleo import (TARGET, Ipa, sup, sigma_pa, vr, primes_upto, No)
from prop41 import (bound_program, exponent_bound, teto_expoente,
                    teste_forte_D1)

falhas = []


def check(cond, msg):
    if not cond:
        falhas.append(msg)
        print("FALHA:", msg)


# --- D1 ---
ok, detalhe = teste_forte_D1()
print("D1:", detalhe["configuracoes"], "configuracoes;",
      "refutacoes:", detalhe["refutacoes"],
      "; falhas do correto:", detalhe["falhas_correto"])
check(ok, f"D1 nao matou as variantes ou o correto falhou: {detalhe}")

# --- teto generalizado == teto do programa para 9/5 ---
for C in ([5, 7, 11], [5, 7, 11, 13, 31, 97, 52361], [5, 13, 19]):
    for r in C:
        for s in (0, 1, 2, 3):
            L = [10 ** 6] * s
            U = [None] * s
            fixed = {5: 2} if 5 in C else {}
            free = [q for q in C if q not in fixed]
            no = No(C, s, fixed, {q: 2 for q in C}, 5)
            A_gen = teto_expoente(no, r, L)
            A_prog = bound_program(r, C, fixed, free, {}, U, L,
                                   variant="correct")
            check(A_gen == A_prog,
                  f"teto gen != prog: C={C} r={r} s={s}: {A_gen} vs {A_prog}")

# --- forca bruta: o teto nunca e violado ---
# Para cada N pequeno (primos <= 13, expoentes pares <= 10), com
# C = primos de N e s = 0..2 desconhecidos ficticios com tetos L
# grandes, verifica a_r <= A para todo r em C.
viol = 0
testados = 0
for primes in ([5, 7], [5, 7, 11], [5, 11, 13], [5, 7, 13]):
    for exps in itertools.product([2, 4, 6, 8, 10], repeat=len(primes)):
        N = list(zip(primes, exps))
        # alvo = I(N) (qualquer N serve: o teto vale amigo por amigo)
        alvo = Fraction(1, 1)
        for p, a in N:
            alvo *= Ipa(p, a)
        no = No(primes, 0, dict(N), dict(N), 5, alvo=alvo)
        for r in primes:
            A = teto_expoente(no, r, [])
            testados += 1
            a_r = dict(N)[r]
            if a_r > A:
                viol += 1
                if viol <= 3:
                    print("violacao:", N, "r=", r, "a_r=", a_r, "A=", A)
check(viol == 0, f"teto violado {viol}x em {testados} (forca bruta)")

print(f"test_prop41: {'OK' if not falhas else f'{len(falhas)} FALHAS'}")
sys.exit(1 if falhas else 0)
