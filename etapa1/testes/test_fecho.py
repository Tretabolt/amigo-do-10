#!/usr/bin/env python3
"""Testes do fecho (Etapa 1). Roda: python3 test_fecho.py

Casos conhecidos (verificados a mao / com sympy):
  sigma(7^2)=57=3*19 -> pin 19 ; sigma(11^2)=133=7*19 -> pin 19 ;
  sigma(13^2)=183=3*61 -> pin 61 ; sigma(31^2)=993=3*331 -> pin 331 ;
  sigma(97^2)=9507=3*3169 -> pin 3169 ; sigma(5^2)=31 -> sem pin ;
  sigma(7^4)=Phi_5(7)=2801 (primo) -> pin 2801 ;
  sigma(7^12)=Phi_13(7)=2^4*3*5^2*7*1922401 -> pin 1922401 ;
  sigma(52361^2)=19*144301457 -> pin 19 (e 144301457, primo ou nao).
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from nucleo import No, sigma_pa, is_prime
from fecho import fecho_sigma, fecho_fixos
from sympy import factorint

falhas = []


def check(cond, msg):
    if not cond:
        falhas.append(msg)
        print("FALHA:", msg)


def pins_de(p, a, C):
    pins, cof, _ = fecho_sigma(p, a, set(C) | {3})
    return pins, cof


casos = [
    (7, 2, [5, 7, 11, 13], {19}),
    (11, 2, [5, 7, 11, 13], {19}),
    (13, 2, [5, 7, 11, 13], {61}),
    (31, 2, [5, 7, 11, 13, 31], {331}),
    (97, 2, [5, 7, 11, 13, 31, 97], {3169}),
    (5, 2, [5, 7, 11, 31], set()),   # 31 em C -> sem pin
    (5, 2, [5, 7, 11], {31}),       # 31 fora de C -> pin
    (7, 4, [5, 7, 11], {2801}),
    (7, 12, [5, 7, 11, 13], {16148168401}),  # Phi_13(7), primo (sympy)
    (13, 4, [5, 7, 11, 13], {30941}),
    (11, 4, [5, 7, 11, 13], {3221}),
]
for p, a, C, esperado in casos:
    pins, cof = pins_de(p, a, C)
    check(pins == esperado, f"fecho sigma({p}^{a}): {pins} != {esperado}")
    check(not cof, f"cofator em sigma({p}^{a}): {cof}")
    # confere contra sympy
    fac = {int(k) for k in factorint(sigma_pa(p, a))}
    check(pins | (set(C) & fac) | ({3} & fac) == fac,
          f"fecho incompleto sigma({p}^{a}): {pins} vs {fac}")

# sigma(52361^2) = Phi_3(52361) = 2741726683, PRIMO (sympy factorint)
pins, cof = pins_de(52361, 2, [5, 7, 11, 13, 31, 97, 52361])
check(pins == {2741726683}, f"fecho sigma(52361^2): {pins}")
check(not cof, f"cofator em sigma(52361^2): {cof}")

# fecho_fixos: pin <= lo mata; pin > lo vira 'pins'
no = No([5, 7, 11, 13, 31], 3, {5: 2, 7: 2}, {5: 2, 7: 2, 11: 2, 13: 2, 31: 2}, 5)
estado, pins, cof = fecho_fixos(no)
check(estado == "pins" and pins == {19},
      f"fecho_fixos 7^2 lo=5: {estado} {pins}")
no2 = No([5, 7, 11, 13], 3, {5: 2, 7: 2}, {5: 2, 7: 2, 11: 2, 13: 2}, 25)
estado2, _, _ = fecho_fixos(no2)
check(estado2 == "morto", f"fecho_fixos 7^2 lo=25 deveria morrer: {estado2}")
# sem fixos alem de 5^2 (31 sem pin)
no3 = No([5, 7, 11, 31], 2, {5: 2}, {5: 2, 7: 2, 11: 2, 31: 2}, 5)
estado3, pins3, cof3 = fecho_fixos(no3)
check(estado3 == "ok" and not pins3, f"fecho_fixos 5^2: {estado3} {pins3}")
# e sem 31 em C, sigma(5^2)=31 e pin
no4 = No([5, 7, 11], 2, {5: 2}, {5: 2, 7: 2, 11: 2}, 5)
estado4, pins4, _ = fecho_fixos(no4)
check(estado4 == "pins" and pins4 == {31},
      f"fecho_fixos 5^2 sem 31 em C: {estado4} {pins4}")

print(f"test_fecho: {'OK' if not falhas else f'{len(falhas)} FALHAS'}")
sys.exit(1 if falhas else 0)
