"""Checagem por forca bruta — Lema 6.10 / Regra 6.11 / Lema 6.12
(cofatores) + numeros da Prop. 7.1.

Lema 6.10: um cofator nao fatorado c (composto, nao potencia de primo)
tem >= 2 fatores primos distintos, todos primos desconhecidos de S.
Regra 6.11: pins + 2*#F > s => no vazio, para F familia de cofatores
dois a dois coprimos e coprimos com P (produto dos pins).
Lema 6.12: sem pins e 2*#F = s => todo desconhecido divide prod(F) e
cada c em F tem exatamente 2 fatores primos distintos.

Metodo: extrair cofatores reais de sigma(p^a) (fatorando tudo com sympy
para conferir) e usar os cofatores justos reais (exatamente 2 fatores
primos distintos) para testar a contagem da Regra 6.11 contra a
contagem real de primos desconhecidos necessarios, incluindo a
fronteira (pins+2#F == s, que NAO dispara) e uma familia invalida
(cofatores nao coprimos). Prop. 7.1: numeros exatos e simulacao da
contagem antiga (dependente da ordem) vs corrigida.
"""
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import sigma_pa, is_prime_power, distinct_prime_factors, primes_upto, report
from sympy import factorint, isprime

SMALL_CUTOFF = 10 ** 5  # primos abaixo disto sao removidos (como no artigo)


def extract_cofactor(p, a, C, pins):
    """sigma(p^a) sem os primos < 10^5, sem C U {3} e sem os pins.
    Retorna (c, fatores_removidos)."""
    n = sigma_pa(p, a)
    fac = factorint(n)
    removed = {}
    c = 1
    for q, e in fac.items():
        if q < SMALL_CUTOFF or q in C or q == 3 or q in pins:
            removed[q] = e
        else:
            c *= q ** e
    return c, removed


def main():
    failures = []
    lines = []

    # ---- Prop. 7.1: numeros exatos ----
    u = sigma_pa(1091, 2)
    v = sigma_pa(50038757, 2)
    lines.append(f"sigma(1091^2) = {u}, primo: {isprime(u)}")
    lines.append(f"sigma(50038757^2) = {v} ({v.bit_length()} bits) = "
                 f"{u} x 2101673659: {v == u * 2101673659}, "
                 f"2101673659 primo: {isprime(2101673659)}")
    if not (u == 1191373 and isprime(u)):
        failures.append("7.1 sigma(1091^2) != 1191373 primo")
    if not (v == 1191373 * 2101673659 and isprime(2101673659)):
        failures.append("7.1 sigma(50038757^2) != 1191373*2101673659")
    old_count = 1 + 2
    new_count = 1 + 1  # pin u + 1 primo restante no cofator
    lines.append(f"regra antiga (ordem q1,p3): {old_count} > s=2 -> mata (ERRADO: "
                 f"os 2 desconhecidos necessarios, u e 2101673659, cabem em s=2)")
    lines.append(f"regra corrigida (6.11, P=u): {new_count} <= s=2 -> vivo")
    lines.append("ordem inversa (p3,q1): regra antiga contaria 2 pins = s -> vivo; "
                 "a contagem antiga depende da ordem, a corrigida (6.11) nao")

    # ---- Lema 6.10: cofatores reais ----
    n_c = 0
    n_comp_nonpp = 0
    n_prime = 0
    n_one = 0
    n_pp = 0
    for p in primes_upto(200):
        if p < 5:
            continue
        for a in (2, 4, 6, 8, 10):
            C = {5, p}
            c, _ = extract_cofactor(p, a, C, pins=set())
            n_c += 1
            if c == 1:
                n_one += 1
            elif isprime(c):
                n_prime += 1
            elif is_prime_power(c):
                n_pp += 1
            else:
                n_comp_nonpp += 1
                facs = distinct_prime_factors(c)
                if len(facs) < 2:
                    failures.append(f"6.10 c={c} de sigma({p}^{a}) com <2 fatores primos")
                for q in facs:
                    if q in C or q == 3 or q < SMALL_CUTOFF:
                        failures.append(f"6.10 fator {q} de c={c} nao e desconhecido")
    lines.append(f"Lema 6.10: {n_c} cofatores extraidos de sigma(p^a) (p<=200, a em "
                 f"{{2,4,6,8,10}}); c=1: {n_one}; primo: {n_prime}; potencia de primo: "
                 f"{n_pp}; composto nao-potencia: {n_comp_nonpp} (todos com >=2 fatores "
                 f"primos distintos, todos desconhecidos)")

    # ---- Cofatores justos reais (Lema 6.12, base da Regra 6.11) ----
    tight = []
    for p in primes_upto(300):
        if p < 5:
            continue
        for a in (2, 4, 6, 8, 10):
            C = {5, p}
            c, _ = extract_cofactor(p, a, C, pins=set())
            if c > 1 and not isprime(c) and not is_prime_power(c):
                facs = distinct_prime_factors(c)
                if len(facs) == 2:
                    tight.append((p, a, c, facs))
    lines.append(f"cofatores justos reais (exatamente 2 fatores primos): {len(tight)}; "
                 f"ex.: {tight[0] if tight else None}")
    if not tight:
        failures.append("6.12 nenhum cofator justo real encontrado")

    # ---- Regra 6.11: contagem vs contagem real ----
    rng = random.Random(20261201)
    pin_pool = [q for q in range(100003, 300000) if isprime(q)]
    n_r611 = 0
    n_fire = 0
    n_fire_verified = 0
    n_boundary_ok = 0
    for _ in range(3000):
        kF = rng.choice([1, 1, 2])
        Fs = rng.sample(tight, kF)
        cs = [c for (_, _, c, _) in Fs]
        if kF == 2 and math.gcd(cs[0], cs[1]) != 1:
            continue
        facs_union = set()
        for (_, _, _, f) in Fs:
            facs_union |= set(f)
        n_pins = rng.choice([0, 1, 2])
        pins = set(rng.sample([q for q in pin_pool if q not in facs_union],
                              min(n_pins, 2)))
        P = 1
        for q in pins:
            P *= q
        if any(math.gcd(c, P) != 1 for c in cs):
            continue
        n_r611 += 1
        rule_count = len(pins) + 2 * len(Fs)
        real_need = len(pins) + sum(len(f) for (_, _, _, f) in Fs)
        if rule_count > real_need:
            failures.append(f"6.11 contagem da regra > real F={cs} pins={pins}")
        for s in range(0, rule_count + 2):
            if rule_count > s:
                n_fire += 1
                if real_need > s:
                    n_fire_verified += 1
                else:
                    failures.append(f"6.11 disparo injustificado F={cs} s={s}")
            elif rule_count == s:
                if len(pins) + len(facs_union) == s:
                    n_boundary_ok += 1
                else:
                    failures.append(f"6.11 fronteira: primos reais != s F={cs}")
    lines.append(f"Regra 6.11: {n_r611} familias (pins, F) testadas; disparos "
                 f"verificados: {n_fire_verified}/{n_fire}; fronteiras (pins+2#F==s) "
                 f"com atribuicao exata: {n_boundary_ok}")
    # familia INVALIDA (cofatores nao coprimos): nao pode contar 2+2.
    q1, q2, q3 = 100003, 100019, 100043  # primos
    c_bad1, c_bad2 = q1 * q2, q2 * q3
    lines.append(f"familia invalida: c1={q1}*{q2}, c2={q2}*{q3} compartilham {q2}: "
                 f"contagem ingenua 2+2=4, necessidade real 3 — a hipotese de "
                 f"coprimalidade da Regra 6.11 e necessaria")
    if math.gcd(c_bad1, c_bad2) == 1:
        failures.append("6.11 familia invalida construida errado (mdc=1)")

    # ---- Lema 6.12: familias justas concretas ----
    # s=2: um cofator justo; s=4: dois cofatores justos coprimos.
    if tight:
        p, a, c, f = tight[0]
        lines.append(f"Lema 6.12 (s=2): sigma({p}^{a}) -> cofator {c} = "
                     f"{f[0]}*{f[1]}; desconhecidos {f} dividem o cofator")
        found4 = None
        for i in range(len(tight)):
            for j in range(i + 1, len(tight)):
                c1, f1 = tight[i][2], tight[i][3]
                c2, f2 = tight[j][2], tight[j][3]
                if math.gcd(c1, c2) == 1 and not (set(f1) & set(f2)):
                    found4 = (tight[i], tight[j])
                    break
            if found4:
                break
        if found4:
            (p1, a1, c1, f1), (p2, a2, c2, f2) = found4
            prod = c1 * c2
            ok12 = all(prod % q == 0 for q in f1 + f2)
            lines.append(f"Lema 6.12 (s=4): cofatores {c1} (de sigma({p1}^{a1})) e "
                         f"{c2} (de sigma({p2}^{a2})), coprimos; desconhecidos "
                         f"{f1 + f2} dividem o produto: {ok12}; cada cofator tem "
                         f"exatamente 2 fatores primos distintos")
            if not ok12:
                failures.append("6.12 desconhecido nao divide prod(F)")
        else:
            failures.append("6.12 nenhuma familia justa s=4 encontrada")

    ok = report("Lema 6.10 / Regra 6.11 / Lema 6.12 (+ Prop. 7.1)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
