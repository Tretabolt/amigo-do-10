"""Testes diferenciais — duas implementacoes independentes, escritas
diretamente dos enunciados, comparadas em milhares de casos aleatorios.

(a) Listagem saturada, Regra 6.6(ii):
    A: forma inteira do Lema 6.7 (d, H = n(q-1)//d, teste inteiro).
    B: referencia por fracoes exatas (rho = rho0/sup(q); H = piso de
       rho/(rho-1) por Fraction; teste pmin*I(q^2)*I(H^2) >= 9/5 direto).
(b) Aprofundamento, secao 6.2:
    A: simula a ramificacao R7 (a += 2 ate I_p/I(p^a) - 1 <= tau).
    B: resolve direto o menor a par com I(p^a) >= I_p/(1+tau) por busca
       binaria exata.
(c) Lower lift, Regra 6.1:
    A: varre B = l+1, l+2, ... enquanto pmin*I(B^2) >= 9/5 (ou > 9/5 se s=1).
    B: busca binaria inteira sobre a desigualdade com fracoes exatas.
"""
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, I_B2, sup, primes_upto, report
from sympy import primerange

rng = random.Random(20261211)
TARGET = Fraction(9, 5)


# ---------------- (a) listagem saturada ----------------
def sat_A(pmin, rho0, q):
    """Retorna ('empty', None) | ('hi', H) | ('free', None)."""
    n, m = rho0.numerator, rho0.denominator
    ab = pmin / TARGET
    a, b = ab.numerator, ab.denominator
    d = n * (q - 1) - m * q
    if d <= 0:
        return ("free", None)
    H = (n * (q - 1)) // d
    if H <= q:
        return ("empty", None)
    if a * (q * q + q + 1) * (H * H + H + 1) >= b * q * q * H * H:
        return ("empty", None)
    return ("hi", H)


def sat_B(pmin, rho0, q):
    rho = rho0 / sup(q)
    if rho <= 1:
        return ("free", None)
    Hf = rho / (rho - 1)
    H = Hf.numerator // Hf.denominator
    if H <= q:
        return ("empty", None)
    if pmin * I_B2(q) * I_B2(H) >= TARGET:
        return ("empty", None)
    return ("hi", H)


def random_pmin():
    ps = rng.sample([5, 7, 11, 13, 17, 19, 23, 29, 31], rng.randint(1, 4))
    out = Fraction(1, 1)
    for p in ps:
        out *= rng.choice([Ipa(p, 2), sup(p)])
    return out


def random_rho0():
    while True:
        m = rng.randint(2, 500)
        n = rng.randint(m + 1, 2 * m - 1)
        f = Fraction(n, m)
        if 1 < f < 2:
            return f


# ---------------- (b) aprofundamento ----------------
def deep_A(Ip, m, tau, p):
    """Simula R7: a += 2 ate Ip/I(p^a) - 1 <= tau."""
    a = m if m % 2 == 0 else m + 1
    while Ip / Ipa(p, a) - 1 > tau:
        a += 2
        if a > 10000:
            raise RuntimeError("deep_A sem teto")
    return a


def deep_B(Ip, m, tau, p):
    """Menor a par >= m com I(p^a) >= Ip/(1+tau), por busca binaria exata
    sobre a grade dos pares (I(p^a) e crescente em a)."""
    need = Ip / (1 + tau)
    a0 = m if m % 2 == 0 else m + 1
    if Ipa(p, a0) >= need:
        return a0
    # hi: dobra ate satisfazer
    k_hi = 1
    while Ipa(p, a0 + 2 * k_hi) < need:
        k_hi *= 2
        if k_hi > 10000:
            raise RuntimeError("deep_B sem teto")
    k_lo = 0  # f(k_lo) < need; f(k_hi) >= need
    while k_hi - k_lo > 1:
        k_mid = (k_lo + k_hi) // 2
        if Ipa(p, a0 + 2 * k_mid) >= need:
            k_hi = k_mid
        else:
            k_lo = k_mid
    return a0 + 2 * k_hi


# ---------------- (c) lower lift ----------------
def lift_A(pmin, l, s):
    """Varredura direta do enunciado."""
    strict = (s == 1)
    B = l
    while True:
        cand = B + 1
        ok = (pmin * I_B2(cand) > TARGET) if strict else (pmin * I_B2(cand) >= TARGET)
        if ok:
            B = cand
        else:
            return B


def lift_B(pmin, l, s):
    """Busca binaria inteira sobre pmin*I(B^2) >= (>) 9/5."""
    strict = (s == 1)

    def holds(B):
        v = pmin * I_B2(B)
        return v > TARGET if strict else v >= TARGET

    if not holds(l + 1):
        return l
    lo, hi = l + 1, l + 2
    while holds(hi):
        hi = hi * 2 - l
        if hi > 10 ** 12:
            raise RuntimeError("lift_B sem teto")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if holds(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    failures = []
    lines = []

    # ---- (a) ----
    big_primes = list(primerange(5, 10 ** 6))
    n_a = 0
    div_a = []
    cnt_a = {"empty": 0, "hi": 0, "free": 0}
    for _ in range(4000):
        pmin = random_pmin()
        rho0 = random_rho0()
        q = int(rng.choice(big_primes))
        ra, rb = sat_A(pmin, rho0, q), sat_B(pmin, rho0, q)
        n_a += 1
        cnt_a[ra[0]] += 1
        if ra != rb:
            div_a.append((pmin, rho0, q, ra, rb))
    # bordas: rho0 perto de 1, q pequeno, H perto de q
    for q in primes_upto(60):
        if q < 5:
            continue
        for m in range(2, 80):
            for n in range(m + 1, 2 * m):
                rho0 = Fraction(n, m)
                pmin = random_pmin()
                ra, rb = sat_A(pmin, rho0, q), sat_B(pmin, rho0, q)
                n_a += 1
                cnt_a[ra[0]] += 1
                if ra != rb:
                    div_a.append((pmin, rho0, q, ra, rb))
    lines.append(f"(a) listagem saturada: {n_a} casos; saidas A: {cnt_a}; "
                 f"divergencias: {len(div_a)}")
    for d in div_a[:5]:
        failures.append(f"(a) divergencia pmin={d[0]} rho0={d[1]} q={d[2]} A={d[3]} B={d[4]}")

    # ---- (b) ----
    n_b = 0
    div_b = []
    for _ in range(2000):
        p = rng.choice([5, 7, 11, 13, 17, 19, 23, 29, 31])
        m = rng.choice([2, 4, 6])
        M = rng.choice([None, m + rng.choice([2, 4, 10, 20])])
        Ip = Ipa(p, M) if M else sup(p)
        T = rng.randint(10, 10 ** 6)
        nf = rng.randint(1, 6)
        tau = Fraction(1, nf * T ** 3)
        aA = deep_A(Ip, m, tau, p)
        aB = deep_B(Ip, m, tau, p)
        n_b += 1
        if aA != aB:
            div_b.append((_P, m, M, tau, aA, aB))
        # conferir pmin/psup derivados coincidem
        if Ipa(p, aA) != Ipa(p, aB):
            div_b.append((p, m, M, tau, "I!=I", aA, aB))
    lines.append(f"(b) aprofundamento: {n_b} casos (primos livres, m em {{2,4,6}}, "
                 f"com/sem teto M); divergencias: {len(div_b)}")
    for d in div_b[:5]:
        failures.append(f"(b) divergencia {d}")

    # ---- (c) ----
    n_c = 0
    div_c = []
    cnt_c = {}
    for _ in range(3000):
        ps = rng.sample([5, 7, 11, 13, 17, 19, 23, 29, 31], rng.randint(1, 4))
        pmin = Fraction(1, 1)
        for p in ps:
            pmin *= rng.choice([Ipa(p, 2), Ipa(p, 4), sup(p)])
        l = rng.randint(5, 500)
        s = rng.choice([1, 2, 3, 4])
        ra, rb = lift_A(pmin, l, s), lift_B(pmin, l, s)
        n_c += 1
        cnt_c[ra == l] = cnt_c.get(ra == l, 0) + 1
        if ra != rb:
            div_c.append((pmin, l, s, ra, rb))
    # bordas de igualdade: pmin = (9/5)/I(B^2) exato -> s=1 (estrito) vs s>=2
    n_edge = 0
    for B in (5, 7, 11, 50, 100, 1000):
        pmin = TARGET / I_B2(B)
        for s in (1, 2):
            ra, rb = lift_A(pmin, B - 1, s), lift_B(pmin, B - 1, s)
            n_edge += 1
            if ra != rb:
                div_c.append((pmin, B - 1, s, ra, rb))
            # s=1: B'' < B (estrito); s>=2: B'' >= B
            if s == 1 and not ra < B:
                failures.append(f"(c) borda s=1 pmin exato B={B} B''={ra} (esperado <B)")
            if s >= 2 and not ra >= B:
                failures.append(f"(c) borda s>=2 pmin exato B={B} B''={ra} (esperado >=B)")
    lines.append(f"(c) lower lift: {n_c} casos aleatorios + {n_edge} bordas de "
                 f"igualdade; divergencias: {len(div_c)}")
    for d in div_c[:5]:
        failures.append(f"(c) divergencia pmin={d[0]} l={d[1]} s={d[2]} A={d[3]} B={d[4]}")

    ok = report("Testes diferenciais", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
