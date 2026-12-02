#!/usr/bin/env python3
"""Prop. 4.1 (teto de expoente) e suas 3 variantes erradas -- checagem.

Implementacao da Prop. 4.1 diretamente do enunciado do artigo
(Fifka, arXiv:2611.28126, secoes 2 e 4), com aritmetica exata.
O nucleo (m_t, omega_r, w_r, W, lambda, beta) e o mesmo ja verificado
na versao anterior deste arquivo; a novidade aqui e a generalizacao
do arnes para o alvo tau arbitrario (secao 10) e o teste forte (D1/D2).

----------------------------------------------------------------------
O PONTO SUTIL DO SECAO 10 (lido com cuidado antes de reescrever)
----------------------------------------------------------------------
O artigo testa o teto em ~58.000 instancias aleatorias de N com
tau = sigma(N)/N ARBITRARIO (nao 9/5).  O teto LITERAL do programa
(P = C u {3}, c_r = 1 se r = 5, 0 senao) NAO vale para N arbitrario:
para N generico vale v_r(sigma(N)) = a_r + v_r(tau), de modo que a
identidade (2.2) do Passo 0 vira v_r(sigma(N)) = a_r - c_r(tau), com
c_r(tau) = -v_r(tau), e o Lema 2.2 generalizado diz que os primos de
sigma(N) estao em S u primos(num tau) -- pois sigma(N) = num(tau) *
(N / den(tau)), logo todo primo de sigma(N) divide num(tau) ou N.
O teto GENERALIZADO A_tau usa P_tau = C u primos(num tau) e c_r(tau)
-- e ESSE sim e um teorema para todo N (expoentes pares).  Para
tau = 9/5, A_tau coincide com o teto do programa (primos(num) = {3},
c_5 = 1, c_r = 0 para r != 5).

Consequencia: o teste aleatorio do secao 10 so e valido com A_tau.
O teste literal A_prog >= a_r em N arbitrario e FALSO em geral
(contraexemplo explicito em (B) abaixo), e qualquer "deteccao" de
variante medida com o teste literal em N arbitrario seria espuria:
as hipoteses (2') do Passo 2 (os t_i em S u {3}) podem falhar para
o N sorteado.  Este script implementa os DOIS tetos e deixa
explicito qual esta sendo testado em cada parte.

PARTES:
  (B) Teste aleatorio do secao 10 (3 categorias, 3000 cada), com o
      teto GENERALIZADO: o correto passa? as variantes sao
      detectadas?  Em separado, quantas vezes o teto LITERAL falha
      em N arbitrario (medindo a falsidade do teste literal).
  (C) Exaustivo pequeno com o teto generalizado.
  (D) TESTE FORTE, em duas camadas:
      (D1) REFUTACAO DIRETA DO PASSO 2: enumeracao de configuracoes
           (r, C, q, a_q) com os primos primitivos t_i exibidos
           explicitamente (fatoracao de Phi_{r^i}(q)).  A afirmacao
           do Passo 2 e uma afirmacao de contagem pura: para q
           desconhecido, j = v_r(a_q+1) <= lambda(W, s-1); para q
           conhecido, j <= lambda(W^(q), s).  As variantes trocam
           s-1 -> s-2 (V1) e s -> s-1 (V2).  Uma configuracao com
           j > lambda_variante (e j <= lambda_correto) REFUTA a
           variante -- independentemente de qualquer N completo.
      (D2) BUSCA END-TO-END: procura N completos satisfazendo (1)
           (v_r(sigma(N)) = a_r - c_r por construcao) e (2')
           (todos os t_i em S u {3}, verificados) com A_variante <
           a_r <= A_correto.  Espera-se 0 deteccoes: a analise de
           folga (ver relatorio) mostra que os t_i necessarios para
           a validade ou carregam folga omega+lambda como
           desconhecidos, ou inflam W_1 como conhecidos, quebrando
           o aperto v = lambda.  A busca confirma empiricamente a
           obstrucao e registra a menor margem pela qual cada
           variante ainda passa (A_variante - a_r minimo).
  (E) Resumo.

As 3 variantes (reconstrucoes da classe descrita no secao 10 --
o artigo nao imprime as 3; documentar como tais):
  V1: termo dos desconhecidos usa lambda(W, s-2) em vez de
      lambda(W, s-1) (so s >= 2; s = 1 e degenerado).
  V2: termo dos livres conhecidos usa lambda(W^(q), s-1) em vez de
      lambda(W^(q), s) (so s >= 1).
  V3: V1 + V2.

Uso:  python3 check_prop41.py [--seed N] [--quick]
Saida: 0 se o correto passa em tudo e (D1) mata as 3 variantes;
       1 se algum teto correto falhar ou (D1) nao matar alguma variante.
"""

import argparse
import itertools
import math
import random
import sys
from fractions import Fraction

from sympy import factorint, isprime, n_order, nextprime, primerange

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import primes_upto, sigma_pa, vr

# ----------------------------------------------------------------------
# Nucleo da Prop. 4.1 (mesmas definicoes da versao anterior, verificadas)
# ----------------------------------------------------------------------

_MT_CACHE = {}


def m_t(r, t):
    """m_t(r) = min_{2<=y<=r-1} y^{r^{t-1}} mod r^t (nivel de Wieferich)."""
    key = (r, t)
    if key not in _MT_CACHE:
        _MT_CACHE[key] = min(pow(y, r ** (t - 1), r ** t) for y in range(2, r))
    return _MT_CACHE[key]


def omega_r(r, L):
    """omega_r(L) = max{t >= 1 : m_t(r) <= L}."""
    t = 1
    while m_t(r, t + 1) <= L:
        t += 1
        if t > 40:
            raise RuntimeError("omega_r sem teto")
    return t


def w_r(q, r):
    """w_r(q) = v_r(q^{r-1} - 1)."""
    return vr(pow(q, r - 1) - 1, r)


def W_counts(C, r, extra=frozenset(), exclude=None, jmax=10):
    """W_j = #{t em C u extra, t != r, t != exclude, t = 1 mod r^j}."""
    P = (set(C) | set(extra)) - {exclude}
    W = {}
    for j in range(1, jmax + 1):
        mod = r ** j
        W[j] = sum(1 for t in P if t != r and t % mod == 1)
    return W


def lam(W, c):
    """lambda(W, c) = max{v >= 0 : W_j + c >= v-j+1 para todo 1<=j<=v}.

    None se c < 0 (degenerado)."""
    if c < 0:
        return None
    v = 0
    while True:
        ok = True
        for j in range(1, v + 2):
            if W.get(j, 0) + c < (v + 1) - j + 1:
                ok = False
                break
        if ok:
            v += 1
        else:
            return v


def floor_log_r(Mplus1, r):
    """floor(log_r(M+1))."""
    k = 0
    p = 1
    while p * r <= Mplus1:
        p *= r
        k += 1
    return k


def exponent_bound(r, C, fixed, free, freeM, U, L, P_extra, c_r,
                   variant="correct"):
    """Teto A da Prop. 4.1, com P = C u P_extra e constante c_r.

    C: primos conhecidos (inclui r).  fixed: {q: expoente}.
    free: lista de livres conhecidos (sem teto).  freeM: {q: M(q)}.
    U: desconhecidos; L: tetos L_i (mesma ordem).  variant:
    'correct' | 'V1' | 'V2' | 'V3'.  Retorna None se a variante for
    degenerada (contagem negativa).
    """
    s = len(U)
    W = W_counts(C, r, extra=P_extra)
    A = c_r
    for q, a in fixed.items():
        A += vr(sigma_pa(q, a), r)
    for q in list(free) + list(freeM):
        if q == r:
            continue
        Wq = W_counts(C, r, extra=P_extra, exclude=q)
        c_known = s - 1 if variant in ("V2", "V3") else s
        lq = lam(Wq, c_known)
        if lq is None:
            return None
        if q in freeM:
            lq = min(lq, floor_log_r(freeM[q] + 1, r))
        if q % r == 1:
            beta = lq
        elif n_order(q, r) % 2 == 1:
            beta = w_r(q, r) + lq
        else:
            beta = 0
        A += beta
    c_unk = s - 2 if (variant in ("V1", "V3") and s >= 2) else s - 1
    # sem desconhecidos o termo e vazio e lambda e irrelevante
    lam_u = lam(W, c_unk) if s > 0 else 0
    if lam_u is None:
        return None
    for Li in L:
        A += omega_r(r, Li) + lam_u
    return A


def bound_program(r, C, fixed, free, freeM, U, L, variant="correct"):
    """Teto do programa: P_extra = {3}, c_r = 1 se r = 5, 0 senao."""
    return exponent_bound(r, C, fixed, free, freeM, U, L, {3},
                          1 if r == 5 else 0, variant)


# --- alvo tau: primos de num(tau) e v_r(tau), via fatoracao em cache ---

_SIGF_CACHE = {}


def sig_factors(p, a):
    """Fatoracao de sigma(p^a) em cache: {primo: expoente}."""
    key = (p, a)
    if key not in _SIGF_CACHE:
        _SIGF_CACHE[key] = factorint(sigma_pa(p, a))
    return _SIGF_CACHE[key]


def tau_primes(N):
    """Primos de num(sigma(N)/N): p com v_p(sigma(N)) > v_p(N)."""
    v_sig = {}
    for p, a in N:
        for q, e in sig_factors(p, a).items():
            v_sig[q] = v_sig.get(q, 0) + e
    v_N = dict(N)
    return {p for p, e in v_sig.items() if e > v_N.get(p, 0)}


def v_tau(N, r):
    """v_r(sigma(N)/N) = v_r(sigma(N)) - a_r."""
    v_sig = sum(sig_factors(p, a).get(r, 0) for p, a in N)
    return v_sig - dict(N).get(r, 0)


def bound_gen(r, C, fixed, free, freeM, U, L, N, variant="correct"):
    """Teto generalizado (secao 10): P_tau = C u primos(num tau),
    c_r(tau) = -v_r(tau).  Teorema para todo N de expoentes pares."""
    extra = tau_primes(N)
    return exponent_bound(r, C, fixed, free, freeM, U, L, extra,
                          -v_tau(N, r), variant)


def tau_of(N):
    n = 1
    s = 1
    for p, a in N:
        n *= p ** a
        s *= sigma_pa(p, a)
    return Fraction(s, n)


# ----------------------------------------------------------------------
# (B) Teste aleatorio do secao 10 (generalizado) + falsidade do literal
# ----------------------------------------------------------------------

def random_instance(rng, category):
    """Gera (N, r, C, fixed, free, freeM, U, L) no protocolo do secao 10.
    Categorias: A = varios termos abertos; B = um unico termo aberto;
    C = niveis de Wieferich muito diferentes."""
    if category == "C":
        r = rng.choice([7, 11, 13])
        primes = [p for p in primes_upto(47) if p >= 5 and p != r]
        k = rng.randint(2, 4)
        ps = rng.sample(primes, k)
        U_small = rng.choice([7, 11, 13, 17, 19, 23])
        U_big = int(nextprime(rng.randint(10 ** 5, 10 ** 6)))
        U_primes = sorted({U_small, U_big} - {r} - set(ps))
        if len(U_primes) < 2:
            U_primes = [11, U_big]
        N = [(r, rng.choice([2, 4, 6]))]
        for p in ps:
            N.append((p, rng.choice([2, 4, 6])))
        U = [(u, rng.choice([2, 4, 6])) for u in U_primes]
        for u, a in U:
            N.append((u, a))
        N.sort()
        C = sorted({p for p, _ in N} - {u for u, _ in U})
        fixed = {p: a for p, a in N if p in C and p != r}
        U_list = [u for u, _ in U]
        return N, r, C, fixed, [], {}, U_list, U_list
    ps = [p for p in primes_upto(47) if p >= 5]
    k = rng.randint(2, 5)
    chosen = sorted(rng.sample(ps, k))
    N = [(p, rng.choice([2, 2, 4, 6, 8, 10, 12])) for p in chosen]
    r = rng.choice(chosen)
    others = [p for p in chosen if p != r]
    fixed, free, freeM, U = {}, [], {}, []
    n_open = 0
    for p in others:
        a = dict(N)[p]
        roll = rng.random()
        if category == "B":
            if n_open == 0 and roll < 0.5:
                n_open += 1
                if roll < 0.25:
                    U.append(p)
                elif roll < 0.4:
                    free.append(p)
                else:
                    freeM[p] = a
            else:
                fixed[p] = a
        else:  # A
            if roll < 0.35:
                U.append(p)
            elif roll < 0.55:
                free.append(p)
            elif roll < 0.70:
                freeM[p] = a + rng.choice([0, 2])
            else:
                fixed[p] = a
    if category == "B" and n_open == 0:
        p = rng.choice(others)
        fixed.pop(p, None)
        U.append(p)
    C = sorted(set(fixed) | set(free) | set(freeM) | {r})
    L = [u for u in U]
    return N, r, C, fixed, free, freeM, U, L


def part_B(rng, n_per_cat=3000):
    print("=" * 70)
    print("(B) TESTE ALEATORIO (secao 10), TETO GENERALIZADO A_tau")
    print("=" * 70)
    tot = {"ok_fail": 0, "V1": 0, "V2": 0, "V3": 0,
           "prog_fail": 0, "attained": 0, "n": 0,
           "drop": {"V1": 0, "V2": 0, "V3": 0}}
    prog_fail_examples = []
    for cat in ("A", "B", "C"):
        for _ in range(n_per_cat):
            N, r, C, fixed, free, freeM, U, L = random_instance(rng, cat)
            ar = dict(N)[r]
            A = bound_gen(r, C, fixed, free, freeM, U, L, N, "correct")
            assert A is not None
            tot["n"] += 1
            if A < ar:
                tot["ok_fail"] += 1
                print("  FALHA do teto correto (generalizado)!",
                      N, "r=", r, "A=", A, "a_r=", ar)
            if A == ar:
                tot["attained"] += 1
            for v in ("V1", "V2", "V3"):
                Av = bound_gen(r, C, fixed, free, freeM, U, L, N, v)
                if Av is not None:
                    if Av < A:
                        tot["drop"][v] += 1
                    if Av < ar:
                        tot[v] += 1
                        print("  !! variante", v, "DETECTADA no aleatorio:", N, r)
            Ap = bound_program(r, C, fixed, free, freeM, U, L, "correct")
            if Ap is not None and Ap < ar:
                tot["prog_fail"] += 1
                if len(prog_fail_examples) < 3:
                    prog_fail_examples.append((N, r, ar, Ap, tau_of(N)))
    print(f"  instancias: {tot['n']} (3 categorias x {n_per_cat})")
    print(f"  teto generalizado correto: {tot['ok_fail']} falhas (esperado 0)")
    print(f"  teto atingido (A == a_r): {tot['attained']} "
          f"({100.0 * tot['attained'] / tot['n']:.1f}%)")
    print(f"  quedas de teto (A_var < A): V1={tot['drop']['V1']}, "
          f"V2={tot['drop']['V2']}, V3={tot['drop']['V3']}")
    print(f"  deteccoes das variantes (A_var < a_r): V1={tot['V1']}, "
          f"V2={tot['V2']}, V3={tot['V3']} (esperado 0: fenomeno reproduzido)")
    print(f"  teto LITERAL do programa em N arbitrario: {tot['prog_fail']} falhas "
          f"em {tot['n']} (o teste literal e FALSO em geral)")
    for N, r, ar, Ap, tau in prog_fail_examples:
        print(f"    ex. literal falha: N={N} r={r} tau={tau} a_r={ar} A_prog={Ap}")
    return tot


# ----------------------------------------------------------------------
# (C) Exaustivo pequeno com o teto generalizado
# ----------------------------------------------------------------------

def part_C():
    print("=" * 70)
    print("(C) EXAUSTIVO PEQUENO, TETO GENERALIZADO A_tau")
    print("=" * 70)
    small_primes = [p for p in primes_upto(23) if p >= 5]
    n = ok_fail = det = att = 0
    det_ex = None
    for k in (2, 3, 4):
        for ps in itertools.combinations(small_primes, k):
            for exps in itertools.product([2, 4], repeat=k):
                N = list(zip(ps, exps))
                for r in ps:
                    others = [p for p in ps if p != r]
                    for split in itertools.product(["f", "l", "u"],
                                                   repeat=len(others)):
                        fixed, free, U = {}, [], []
                        for p, kind in zip(others, split):
                            a = dict(N)[p]
                            if kind == "f":
                                fixed[p] = a
                            elif kind == "l":
                                free.append(p)
                            else:
                                U.append(p)
                        C = sorted(set(fixed) | set(free) | {r})
                        ar = dict(N)[r]
                        A = bound_gen(r, C, fixed, free, {}, U, U, N, "correct")
                        n += 1
                        if A < ar:
                            ok_fail += 1
                            print("  FALHA exaustiva!", N, r, A, ar)
                        if A == ar:
                            att += 1
                        for v in ("V1", "V2", "V3"):
                            Av = bound_gen(r, C, fixed, free, {}, U, U, N, v)
                            if Av is not None and Av < ar:
                                det += 1
                                if det_ex is None:
                                    det_ex = (v, N, r, C, U, ar, A, Av)
    print(f"  instancias: {n}; falhas do correto: {ok_fail} (esperado 0); "
          f"atingido: {att}")
    print(f"  deteccoes das variantes: {det} (esperado 0)")
    if det_ex:
        print("  ex.:", det_ex)
    return n, ok_fail, det


# ----------------------------------------------------------------------
# (D1) Refutacao direta do Passo 2
# ----------------------------------------------------------------------

_PRIMFAC_CACHE = {}
_CAND_PRIMES = {}


def _cand_primes_1mod(r, i, limit=3_000_000):
    """Primos <= limit que sao = 1 (mod r^i), em cache por (r, i)."""
    key = (r, i)
    if key not in _CAND_PRIMES:
        mod = r ** i
        _CAND_PRIMES[key] = [p for p in primerange(2, limit) if p % mod == 1]
    return _CAND_PRIMES[key]


def primitive_factor(q, r, i):
    """Um primo primitivo de Phi_{r^i}(q), i.e. p | Phi_{r^i}(q) com
    ord_p(q) = r^i.  i = 1: fatora Phi_r(q) (pequeno).  i = 2: divisao
    por primos = 1 (mod r^2) ate 3.000.000, verificando a ordem.
    Retorna o primo ou None (nao encontrado).  Em cache."""
    key = (q, r, i)
    if key in _PRIMFAC_CACHE:
        return _PRIMFAC_CACHE[key]
    res = None
    if i == 1:
        Phi = (q ** r - 1) // (q - 1)
        for p in factorint(Phi):
            if n_order(q, p) == r:
                res = p
                break
    else:
        N = (q ** (r * r) - 1) // (q ** r - 1)
        for p in _cand_primes_1mod(r, 2):
            if N % p == 0 and n_order(q, p) == r * r:
                res = p
                break
    _PRIMFAC_CACHE[key] = res
    return res


def part_D1():
    print("=" * 70)
    print("(D1) TESTE FORTE -- REFUTACAO DIRETA DO PASSO 2")
    print("=" * 70)
    print("  Para cada configuracao (r, C, q, a_q) com j = v_r(a_q+1) >= 1,")
    print("  exibem-se os t_i | Phi_{r^i}(q) (um por nivel) e colocam-se")
    print("  em S: os que ja estao em C ficam conhecidos, os demais sao")
    print("  desconhecidos (s e contado a partir dai).  Afirmacao correta:")
    print("    q desconhecido: j <= lambda(W, s-1);  q conhecido: j <= lambda(W^(q), s).")
    print("  Variantes: V1 troca s-1 -> s-2; V2 troca s -> s-1.")
    rs = [5, 7, 11, 13]
    small = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    # expoentes candidatos por r: a par com v_r(a+1) em {1, 2} (2 menores por j)
    a_cands = {}
    for r in rs:
        by_j = {}
        for a in range(2, 400, 2):
            j = vr(a + 1, r)
            if j in (1, 2):
                by_j.setdefault(j, []).append(a)
        a_cands[r] = [(a, j) for j in (1, 2) for a in by_j.get(j, [])[:2]]
    stats = {"n": 0, "skipped_t": 0, "ok_fail": 0,
             "V1_ref": 0, "V2_ref": 0, "V3_ref": 0}
    ref_ex = {"V1": None, "V2": None, "V3": None}
    for r in rs:
        others = [p for p in small if p not in (r, 5)][:6]
        C_sets = [sorted({5, r})]
        for extra in others:
            C_sets.append(sorted({5, r, extra}))
        for C in C_sets:
            P = sorted(set(C) | {3})
            W = W_counts(C, r, extra={3})
            for q in small:
                if q == r or q == 3:
                    continue
                for a, j in a_cands[r]:
                    # t_i's explicitos (um por nivel 1..j)
                    ts = []
                    ok_t = True
                    for i in range(1, j + 1):
                        t = primitive_factor(q, r, i)
                        if t is None:
                            ok_t = False
                            break
                        ts.append(t)
                    if not ok_t:
                        stats["skipped_t"] += 1
                        continue
                    if len(set(ts)) != j or q in ts:
                        continue
                    if q in C:
                        # q conhecido: desconhecidos = t_i fora de C
                        s = sum(1 for t in ts if t not in C)
                        if s < 1:
                            continue  # V2 degenerado em s = 0
                        Wq = W_counts(C, r, extra={3}, exclude=q)
                        lam_ok = lam(Wq, s)
                        lam_v2 = lam(Wq, s - 1)
                        stats["n"] += 1
                        if j > lam_ok:
                            stats["ok_fail"] += 1
                            print("  FALHA do correto (conhecido)!",
                                  r, C, q, a, j, ts, s, lam_ok)
                        if j > lam_v2:
                            stats["V2_ref"] += 1
                            if ref_ex["V2"] is None:
                                ref_ex["V2"] = (r, C, q, a, j, ts, s, lam_ok, lam_v2)
                            stats["V3_ref"] += 1
                            if ref_ex["V3"] is None:
                                ref_ex["V3"] = (r, C, q, a, j, ts, s, lam_ok, lam_v2, "via V2")
                    else:
                        # q desconhecido: desconhecidos = {q} + t_i fora de C
                        s = 1 + sum(1 for t in ts if t not in C)
                        lam_ok = lam(W, s - 1)
                        lam_v1 = lam(W, s - 2)
                        stats["n"] += 1
                        if j > lam_ok:
                            stats["ok_fail"] += 1
                            print("  FALHA do correto (desconhecido)!",
                                  r, C, q, a, j, ts, s, lam_ok)
                        if lam_v1 is not None and j > lam_v1:
                            stats["V1_ref"] += 1
                            if ref_ex["V1"] is None:
                                ref_ex["V1"] = (r, C, q, a, j, ts, s, lam_ok, lam_v1)
                            stats["V3_ref"] += 1
                            if ref_ex["V3"] is None:
                                ref_ex["V3"] = (r, C, q, a, j, ts, s, lam_ok, lam_v1, "via V1")
    print(f"  configuracoes testadas: {stats['n']} "
          f"(ignoradas por falta de t_i explicito: {stats['skipped_t']})")
    print(f"  falhas da afirmacao CORRETA do Passo 2: {stats['ok_fail']} (esperado 0)")
    print(f"  refutacoes: V1={stats['V1_ref']}, V2={stats['V2_ref']}, V3={stats['V3_ref']}")
    for v in ("V1", "V2", "V3"):
        ex = ref_ex[v]
        if ex:
            print(f"    refutacao minima {v}: r={ex[0]} C={ex[1]} q={ex[2]} a_q={ex[3]} "
                  f"j={ex[4]} t_i={ex[5]} s={ex[6]} lambda_correto={ex[7]} "
                  f"lambda_variante={ex[8]}")
    return stats


# ----------------------------------------------------------------------
# (D2) Busca end-to-end (N completos, (1) + (2') verificados)
# ----------------------------------------------------------------------

# expoentes candidatos por r com v_r(a+1) >= 1 (justos) + o trivial 2
CAND_EXP = {5: [2, 4, 24], 7: [2, 20, 48, 146],
            11: [2, 10, 120], 13: [2, 12, 168]}


def sigma_prod(N):
    s = 1
    for p, a in N:
        s *= sigma_pa(p, a)
    return s


def part_D2():
    print("=" * 70)
    print("(D2) BUSCA END-TO-END -- N completos com (1) e (2')")
    print("=" * 70)
    print("  Constroi N com v_r(sigma(N)) = a_r - c_r por construcao")
    print("  (a_r := V + c_r, V = soma dos v_r(sigma(q^a_q)), q != r) e")
    print("  com todos os t_i de cada q com j >= 1 em S u {3} (verificado")
    print("  por fatoracao).  Procura A_variante < a_r <= A_correto.")
    rs = [7, 11, 13, 5]
    small = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    found = {"V1": [], "V2": [], "V3": []}
    min_margin = {"V1": None, "V2": None, "V3": None}  # min(A_v - a_r)
    n_checked = 0
    n_cand = 0
    for r in rs:
        others = [p for p in small if p not in (r, 5)][:5]
        C_sets = [sorted({5, r})]
        for extra in others:
            C_sets.append(sorted({5, r, extra}))
        for C in C_sets:
            pool = [p for p in small if p not in C and p != r]
            for nU in (1, 2):
                for U in itertools.combinations(pool, nU):
                    knowns = [q for q in C if q != r]
                    # cada conhecido: fixo (a=2) ou livre (expoente candidato)
                    for assign in itertools.product(["f", "l"], repeat=len(knowns)):
                        for expU in itertools.product(CAND_EXP[r], repeat=nU):
                            exps = {}
                            free = []
                            fixed = {}
                            ok_assign = True
                            for q, kind in zip(knowns, assign):
                                if kind == "f":
                                    fixed[q] = 2
                                    exps[q] = 2
                                else:
                                    free.append(q)
                            for q, a in zip(U, expU):
                                exps[q] = a
                            # expoentes dos livres: 2 ou o candidato justo
                            for expF in itertools.product([2] + CAND_EXP[r][1:],
                                                          repeat=len(free)):
                                for q, a in zip(free, expF):
                                    exps[q] = a
                                n_cand += 1
                                # (1): V = soma v_r(sigma(q^a)) q != r
                                V = sum(vr(sigma_pa(q, exps[q]), r)
                                        for q in exps if q != r)
                                c_r = 1 if r == 5 else 0
                                ar = V + c_r
                                if ar < 2 or ar % 2 == 1:
                                    continue
                                exps[r] = ar
                                # (2'): t_i's de cada q != r com j >= 1 em S u {3}
                                S = set(exps)
                                ok2 = True
                                for q in exps:
                                    if q == r:
                                        continue
                                    o = n_order(q, r)
                                    a = exps[q]
                                    if (a + 1) % o != 0:
                                        continue
                                    j = vr(a + 1, r)
                                    for i in range(1, j + 1):
                                        t = primitive_factor(q, r, i)
                                        if t is None or (t not in S and t != 3):
                                            ok2 = False
                                            break
                                    if not ok2:
                                        break
                                if not ok2:
                                    continue
                                # instancia valida: verificar (1) exatamente
                                N = sorted(exps.items())
                                assert vr(sigma_prod(N), r) == ar - c_r, (N, r)
                                A = bound_program(r, C, fixed, free, {}, list(U),
                                                  list(U), "correct")
                                n_checked += 1
                                for v in ("V1", "V2", "V3"):
                                    Av = bound_program(r, C, fixed, free, {}, list(U),
                                                       list(U), v)
                                    if Av is None:
                                        continue
                                    margin = Av - ar
                                    if (min_margin[v] is None
                                            or margin < min_margin[v][0]):
                                        min_margin[v] = (margin, N, r, C, list(U),
                                                         ar, A, Av)
                                    if Av < ar:
                                        found[v].append((N, r, C, list(U), ar, A, Av))
    print(f"  candidatos construidos: {n_cand}; "
          f"instancias validas ((1)+(2')) examinadas: {n_checked}")
    for v in ("V1", "V2", "V3"):
        print(f"  deteccoes end-to-end {v}: {len(found[v])} "
              f"(esperado 0 -- obstrucao estrutural)")
        for ex in found[v][:3]:
            print("    ", ex)
        mm = min_margin[v]
        if mm:
            print(f"    menor margem A_{v} - a_r: {mm[0]} em N={mm[1]} r={mm[2]} "
                  f"C={mm[3]} U={mm[4]} a_r={mm[5]} A={mm[6]} A_{v}={mm[7]}")
    return found, n_checked


# ----------------------------------------------------------------------
# main
# ----------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261201)
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    rng = random.Random(args.seed)
    n_per_cat = 800 if args.quick else 3000

    totB = part_B(rng, n_per_cat)
    nC, okC, detC = part_C()
    statsD1 = part_D1()
    foundD2, nD2 = part_D2()

    print("=" * 70)
    print("RESUMO")
    print("=" * 70)
    ok = True
    print(f"(B) aleatorio generalizado: {totB['n']} inst.; correto "
          f"{totB['ok_fail']} falhas; variantes detectadas "
          f"V1={totB['V1']} V2={totB['V2']} V3={totB['V3']} "
          f"(fenomeno reproduzido: 0); teto literal falha {totB['prog_fail']}x")
    print(f"(C) exaustivo: {nC} inst.; correto {okC} falhas; "
          f"variantes {detC} deteccoes")
    print(f"(D1) Passo 2 direto: {statsD1['n']} config.; correto "
          f"{statsD1['ok_fail']} falhas; refutacoes V1={statsD1['V1_ref']} "
          f"V2={statsD1['V2_ref']} V3={statsD1['V3_ref']}")
    print(f"(D2) end-to-end: {nD2} inst. validas; deteccoes "
          f"V1={len(foundD2['V1'])} V2={len(foundD2['V2'])} V3={len(foundD2['V3'])}")
    if totB["ok_fail"] or okC or statsD1["ok_fail"]:
        print("PROBLEMA: o teto CORRETO falhou em algum lugar.")
        ok = False
    if statsD1["V1_ref"] == 0 or statsD1["V2_ref"] == 0 or statsD1["V3_ref"] == 0:
        print("PROBLEMA: (D1) nao refutou alguma variante.")
        ok = False
    if totB["V1"] or totB["V2"] or totB["V3"] or detC:
        print("NOTA: o teste aleatorio/exaustivo DETECTOU alguma variante "
              "(nao era o esperado; verificar).")
    print("VEREDITO:", "PASSOU" if ok else "FALHOU")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
