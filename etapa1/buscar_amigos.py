#!/usr/bin/env python3
"""Busca de amigos de 10 com todos os expoentes pares (v3).

Podas (além da v2):
  * requerido perdido: primo requerido q nao escolhido com q < p_min
    (proximo primo possivel) nunca mais pode entrar -> ramo morto;
  * requeridos demais: #requeridos_faltando > slots restantes;
  * produto minimo: prod * prod I(q^2) (q requeridos faltando) >= 9/5
    -> ramo morto (== 9/5 e registrado como amigo exato).
3 e impossivel (ver v2). Completamento por p* unico (ver v2).
Uso: python3 buscar_amigos.py [segundos] [max_primos]
Salva os amigos em amigos.json.
"""
import bisect
import json
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import Ipa, primes_upto, is_prime, fatorar, sigma_pa, primos_de_numero

TARGET = Fraction(9, 5)
ALLOWED = primos_de_numero(TARGET.numerator)  # primos de num(alvo); {3} para 9/5
T0 = time.time()
BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
MAX_PRIMOS = int(sys.argv[2]) if len(sys.argv) > 2 else 10

PRIMOS = primes_upto(1000000)
achados = []
nos = [0]
_cache_fs = {}


def fatores_sigma(p, a):
    """Primos de sigma(p^a); None se houver cofator nao fatorado."""
    if (p, a) in _cache_fs:
        return _cache_fs[(p, a)]
    f, cof = fatorar(sigma_pa(p, a))
    out = None if cof else set(f)
    _cache_fs[(p, a)] = out
    return out


def verifica_amigo(chosen):
    """Verificacao independente: sigma(N)/N == 9/5 e fecho."""
    from nucleo import sigma_pa as _sp
    N = 1
    sig = 1
    for q, aa in chosen:
        N *= q ** aa
        sig *= _sp(q, aa)
    if sig * TARGET.denominator != N * TARGET.numerator:
        return False
    primos = {q for q, _ in chosen}
    for q, aa in chosen:
        fs = fatores_sigma(q, aa)
        if fs is None or not (fs - ALLOWED <= primos):
            return False
    return True


def registra(chosen):
    if not verifica_amigo(chosen):
        print("AMIGO INVALIDO (rejeitado):", list(chosen), flush=True)
        return
    N = 1
    for q, aa in chosen:
        N *= q ** aa
    achados.append((N, list(chosen)))
    print("AMIGO:", N, list(chosen), flush=True)


def completamento(prod, last_p, escolhidos, required):
    """Fecha com UM primo (p* unico). Devolve (p, a) ou None."""
    R = TARGET / prod
    n, m = R.numerator, R.denominator
    p = m // (n - m) + 1
    if p <= last_p or not is_prime(p):
        return None
    d = n - (n - m) * p
    if d <= 0 or m % d != 0:
        return None
    t = m // d
    a = 0
    while t % p == 0:
        t //= p
        a += 1
    if t != 1 or a < 2 or a % 2 == 1:
        return None
    fs = fatores_sigma(p, a)
    if fs is None:
        return None
    req2 = (required | fs) - ALLOWED
    if not req2 <= (escolhidos | {p}):
        return None
    if 5 not in (escolhidos | {p}):
        return None
    return (p, a)


def teto_sup(R_rem, k):
    if k <= 0 or R_rem <= 1:
        return 0
    r = float(R_rem) ** (1.0 / k)
    if r <= 1.0:
        return 0
    return int(r / (r - 1.0) * 1.05) + 10


EXP_BR = (2, 4, 6, 8)


def dfs(chosen, prod, required, idx):
    nos[0] += 1
    if nos[0] % 5000 == 0:
        print(f"... nos={nos[0]} achados={len(achados)} "
              f"t={time.time() - T0:.0f}s", flush=True)
    if time.time() - T0 > BUDGET:
        raise TimeoutError
    last_p = chosen[-1][0] if chosen else 2
    escolhidos = {q for q, _ in chosen}
    faltando = required - escolhidos - ALLOWED
    slots = MAX_PRIMOS - len(chosen)
    # poda: requeridos demais
    if len(faltando) > slots:
        return
    R_rem = TARGET / prod
    n, m = R_rem.numerator, R_rem.denominator
    p_min = max(m // (n - m) + 1, last_p + 1)
    # poda: requerido perdido (nao pode mais ser adicionado)
    if any(q < p_min for q in faltando):
        return
    # poda: produto minimo dos requeridos
    p_min_prod = prod
    for q in faltando:
        p_min_prod *= Ipa(q, 2)
    if p_min_prod > TARGET:
        return
    if p_min_prod == TARGET:
        # todos os faltando com expoente 2 fecham exatamente
        registra(chosen + [(q, 2) for q in sorted(faltando)])
        return
    # 1. completar com UM primo
    comp = completamento(prod, last_p, escolhidos, required)
    if comp is not None:
        registra(chosen + [comp])
    # 2. ramificar
    if len(chosen) >= MAX_PRIMOS - 1:
        return
    k_rest = MAX_PRIMOS - len(chosen) - 1
    p_max = teto_sup(R_rem, k_rest + 1)
    j0 = bisect.bisect_left(PRIMOS, p_min, idx)
    for j in range(j0, len(PRIMOS)):
        p = PRIMOS[j]
        if p > p_max:
            break
        if time.time() - T0 > BUDGET:
            raise TimeoutError
        for a in EXP_BR:
            v = Ipa(p, a)
            if prod * v >= TARGET:
                break
            fs = fatores_sigma(p, a)
            if fs is None:
                continue
            req2 = (required | fs) - ALLOWED
            if any(q <= p and q not in escolhidos for q in req2):
                continue
            if k_rest > 0:
                pn = PRIMOS[j + 1] if j + 1 < len(PRIMOS) else p + 2
                if prod * v * Fraction(pn, pn - 1) ** k_rest <= TARGET:
                    continue
            dfs(chosen + [(p, a)], prod * v, req2, j + 1)


try:
    dfs([], Fraction(1, 1), set(), 2)  # comeca em 5
except TimeoutError:
    print("TEMPO ESGOTADO")
print(f"nos={nos[0]} achados={len(achados)} tempo={time.time() - T0:.1f}s")
with open("amigos.json", "w") as f:
    json.dump([[N, [[p, a] for p, a in am]] for N, am in achados], f)
for N, amigo in achados:
    print("RESUMO:", N, amigo)
