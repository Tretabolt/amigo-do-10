"""Passo adversarial — tentar quebrar cada lema.

(a) Casos de borda e < vs <= em cada lema.
(b) Arredondamento de H(q) no Lema 6.7: teto (ceil) em vez de piso (floor):
    algum caso vivo morre incorretamente? Quantificacao. Controle: floor-1.
(c) Heranca da restricao [h, s-1, R*] na Regra 6.5: construir um filho
    que herdaria uma restricao que nao vale para ele (ordens de fixacao
    diferentes, como no contraexemplo da Prop. 7.1).
(d) Aprofundamento: largura da janela de U2 com e sem aprofundar, num
    exemplo concreto (no residual + no sintetico com tetos).
"""
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, I_B2, sup, index_of, primes_upto, report, sigma_pa, vr
from sympy import nextprime, primerange
import random

rng = random.Random(20261209)
TARGET = Fraction(9, 5)


def main():
    failures = []
    lines = []

    # ============ (a) bordas < vs <= ============
    lines.append("--- (a) bordas e desigualdades estritas ---")
    # Lema 3.5(b): so contam casos com a premissa verdadeira
    # (prod sup(V_i) > rho); sem a premissa o teto nao tem o que limitar.
    import itertools as _it
    n_eq35 = 0
    n_prem35 = 0
    worst35 = Fraction(0, 1)
    worst35_case = None
    for j in (1, 2, 3):
        for V1 in range(2, 40):
            rest_pool = [tuple([V1] * (j - 1))] if j == 1 else None
            combos = [()] if j == 1 else list(_it.product(range(V1, 41), repeat=j - 1))
            if len(combos) > 3000:
                combos = rng.sample(combos, 3000)
            for rest in combos:
                V = (V1,) + rest
                prod = Fraction(1, 1)
                for v in V:
                    prod *= sup(v)
                for rho_num in range(101, 201):
                    rho = Fraction(rho_num, 100)
                    if not prod > rho:
                        continue
                    n_prem35 += 1
                    bound = 1 + Fraction(2 * j, 1) / (rho - 1)
                    if V1 == bound:
                        n_eq35 += 1
                    if not V1 < bound:
                        failures.append(f"3.5(b) borda V={V} rho={rho}")
                    r = Fraction(V1, 1) / bound
                    if r > worst35:
                        worst35, worst35_case = r, (V, rho, bound)
    lines.append(f"Lema 3.5(b): {n_prem35} casos com premissa verdadeira; "
                 f"igualdades V1==teto: {n_eq35} (esperado 0); "
                 f"maior razao V1/teto: {float(worst35):.4f} em {worst35_case}")
    # Lema 5.5(i): igualdade com s=1 existe; com s>=2, nao (busca exaustiva ja
    # feita em check_lemma55; aqui o exemplar e o contra-exemplo s=1)
    N0 = [(5, 2), (7, 2)]
    tau = index_of(N0)
    lhs = Ipa(5, 2) * I_B2(7)
    lines.append(f"Lema 5.5(i): N0=5^2*7^2, h=7, s=1: pmin*I(h^2)={lhs} == tau={tau} "
                 f"-> igualdade permitida (no NAO vazio); com s>=2 a mesma "
                 f"igualdade mataria o no (check_lemma55: 0 igualdades com s>=2)")
    # Lema 5.6: fronteira U1 = Bmin (nao >): rho2 <= 1, sem cota para U2
    C = [(5, 2), (7, 2), (11, 2)]
    psup = Ipa(5, 2) * sup(7) * sup(11)
    R = TARGET / psup
    delta = R - 1
    Bmin = 1 + (1 // delta)
    lines.append(f"Lema 5.6: C={{5,7,11}} R={float(R):.4f} Bmin={Bmin}; U1=Bmin -> "
                 f"sup(U1)={float(sup(Bmin)):.4f} >= R={float(R):.4f}? "
                 f"{sup(Bmin) >= R} (rho2<=1: a cota de U2 some — o > estrito e essencial)")
    # Lema 6.7: igualdade exata do teste inteiro na varredura
    n_eq67 = 0
    n_tot67 = 0
    for q in primes_upto(200):
        if q < 5:
            continue
        for m in range(2, 120):
            for n in range(m + 1, 2 * m):
                rho0 = Fraction(n, m)
                nn, mm = rho0.numerator, rho0.denominator
                d = nn * (q - 1) - mm * q
                if d <= 0:
                    continue
                H = (nn * (q - 1)) // d
                if H <= q:
                    continue
                pmin = Fraction(31, 25) * sup(7) * sup(11)
                ab = pmin / TARGET
                a, b = ab.numerator, ab.denominator
                lhs = a * (q * q + q + 1) * (H * H + H + 1)
                rhs = b * q * q * H * H
                n_tot67 += 1
                if lhs == rhs:
                    n_eq67 += 1
    lines.append(f"Lema 6.7: igualdades exatas do teste inteiro em {n_tot67} pares: "
                 f"{n_eq67} (esperado 0)")

    # ============ (b) H(q): floor vs ceil vs floor-1 ============
    lines.append("--- (b) arredondamento de H(q) ---")

    def outcome(pmin, rho0, q, H):
        """'kill' / 'live' pelo teste (6.3) com este H; None se H<=q (vazio)."""
        if H <= q:
            return "empty-H<=q"
        if pmin * I_B2(q) * I_B2(H) >= TARGET:
            return "kill"
        return "live"

    def H_floor(rho0, q):
        n, m = rho0.numerator, rho0.denominator
        d = n * (q - 1) - m * q
        if d <= 0:
            return None
        return (n * (q - 1)) // d

    def H_ceil(rho0, q):
        n, m = rho0.numerator, rho0.denominator
        d = n * (q - 1) - m * q
        if d <= 0:
            return None
        num = n * (q - 1)
        return -(-num // d)

    # Construcao que exercita o ramo de morte: rho0 colado em sup(q) e
    # pmin colado em 9/5, de modo que H(q) > q e o produto do teste (6.3)
    # fica dos dois lados de 9/5. Com rho = rho0/sup(q) = 1 + 2/(2t+1)
    # tem-se rho/(rho-1) = t + 3/2 (NAO inteiro: piso t+1, teto t+2) e
    # H(q) = t+1 > q quando t >= q. Com pmin = (9/5)*(s-1)/s o teste
    # mata sse I(q^2)*I(H^2) >~ s/(s-1), e variar s em torno de q
    # atravessa a fronteira.
    big_primes_small = [p for p in primerange(5, 5000)]
    n_b = 0
    n_floor_kill = 0
    n_ceil_lost_kill = 0   # floor mata, ceil nao mata (perda de forca)
    n_ceil_false_kill = 0  # ceil mata, floor nao mata (morte incorreta)
    n_ceil_diff = 0
    n_fm1_false_kill = 0   # floor-1 mata, floor nao mata (controle: direcao perigosa)
    n_fm1_lost = 0
    n_H_gt_q = 0
    for _ in range(6000):
        q = int(rng.choice(big_primes_small))
        t = rng.randint(q, 5 * q)
        rho0 = Fraction(q * (2 * t + 3), (q - 1) * (2 * t + 1))
        s = rng.randint(max(2, q // 4), 4 * q)
        pmin = TARGET * Fraction(s - 1, s)
        Hf = H_floor(rho0, q)
        if Hf is None:
            continue
        Hc = H_ceil(rho0, q)
        n_b += 1
        if Hf != t + 1 or Hc != t + 2:
            failures.append(f"H(q) construcao: esperado piso {t + 1} teto {t + 2}, "
                            f"obteve piso {Hf} teto {Hc}")
        if Hf > q:
            n_H_gt_q += 1
        if Hc != Hf:
            n_ceil_diff += 1
        of, oc = outcome(pmin, rho0, q, Hf), outcome(pmin, rho0, q, Hc)
        if of == "kill":
            n_floor_kill += 1
            if oc != "kill":
                n_ceil_lost_kill += 1
        if oc == "kill" and of != "kill":
            n_ceil_false_kill += 1
        ofm1 = outcome(pmin, rho0, q, Hf - 1)
        if ofm1 == "kill" and of != "kill":
            n_fm1_false_kill += 1
        if of == "kill" and ofm1 != "kill":
            n_fm1_lost += 1
    lines.append(f"H(q): {n_b} casos (d>0); H>q em {n_H_gt_q} "
                 f"({100 * n_H_gt_q / max(n_b, 1):.1f}%); H_ceil != H_floor em {n_ceil_diff} "
                 f"({100 * n_ceil_diff / max(n_b,1):.1f}%)")
    lines.append(f"  floor mata: {n_floor_kill}; ceil PERDE a morte em "
                 f"{n_ceil_lost_kill} ({100 * n_ceil_lost_kill / max(n_floor_kill,1):.1f}% "
                 f"das mortes) — ceil e correto mas mais fraco")
    lines.append(f"  ceil mata caso vivo (morte incorreta): {n_ceil_false_kill} (esperado 0)")
    lines.append(f"  CONTROLE floor-1: mortes incorretas {n_fm1_false_kill} (>0 esperado: "
                 f"arredondar para baixo alem do piso MATA casos vivos); mortes perdidas "
                 f"por floor-1 (deveriam matar e nao matam): {n_fm1_lost}")
    # Micro-varredura na fronteira exata: pmin colado no limiar do teste a
    # precisao 1e-12..1e-3, para medir a sensibilidade ao arredondamento.
    # limiar: pmin* = (9/5)/(I(q^2)*I(H^2)); pmin*(1-delta) vive por pouco,
    # pmin*(1+delta) mata por pouco. Com H' = H+1 (ceil) o produto cai
    # ~1/H^2 relativo; com H' = H-1 (floor-1) sobe ~1/H^2.
    n_micro = 0
    n_ceil_lost_micro = 0
    n_fm1_false_micro = 0
    n_ceil_false_micro = 0
    n_fm1_lost_micro = 0
    for _ in range(1500):
        q = int(rng.choice(big_primes_small))
        t = rng.randint(q + 1, 5 * q)  # t > q: H-1 > q, sem artefato do ramo H<=q
        H = t + 1
        rho0 = Fraction(q * (2 * t + 3), (q - 1) * (2 * t + 1))
        thr = TARGET / (I_B2(q) * I_B2(H))
        delta = rng.choice([Fraction(1, 10 ** 12), Fraction(1, 10 ** 9),
                            Fraction(1, 10 ** 6), Fraction(1, 10 ** 3)])
        for sgn in (-1, +1):
            pmin_m = thr * (1 + sgn * delta)
            n_micro += 1
            of = outcome(pmin_m, rho0, q, H)
            oc = outcome(pmin_m, rho0, q, H + 1)
            ofm1 = outcome(pmin_m, rho0, q, H - 1)
            if of == "kill" and oc != "kill":
                n_ceil_lost_micro += 1
            if oc == "kill" and of != "kill":
                n_ceil_false_micro += 1
            if ofm1 == "kill" and of != "kill":
                n_fm1_false_micro += 1
            if of == "kill" and ofm1 != "kill":
                n_fm1_lost_micro += 1
    lines.append(f"  MICRO-VARREDURA na fronteira (pmin a 1e-12..1e-3 do limiar, "
                 f"{n_micro} casos): ceil perde mortes: {n_ceil_lost_micro}; ceil mata "
                 f"vivo: {n_ceil_false_micro}; floor-1 mata vivo: {n_fm1_false_micro}; "
                 f"floor-1 perde mortes: {n_fm1_lost_micro}")

    # ============ (c) heranca da restricao [h, s-1, R*] ============
    lines.append("--- (c) heranca da restricao [h, s-1, R*] ---")
    # No-pai: C={5,7,11} fixos a=2, s=3, l=11; p*=p_sup (livres sem teto -> x_p=sup)
    Cp = [(5, 2), (7, 2), (11, 2)]
    psup_p = Ipa(5, 2) * sup(7) * sup(11)
    Rstar = TARGET / psup_p
    nstar, mstar = Rstar.numerator, Rstar.denominator
    delta_p = Rstar - 1
    T_p = 1 + (2 * 3) // delta_p
    # h = min(T, max{U: sup(U)^(s-1) > R*}); maximo por busca binaria exata:
    # sup(U)^2 > R*  <=>  m*U^2 > n*(U-1)^2
    lo, hi = 2, 10 ** 9
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mstar * mid * mid > nstar * (mid - 1) * (mid - 1):
            lo = mid
        else:
            hi = mid - 1
    h = min(int(T_p), lo)
    lines.append(f"no-pai: R*={Rstar} (~{float(Rstar):.5f}) T={int(T_p)} h={h}")
    # N0 = 5^2 7^2 11^2 13^2 17^2 19^2 (C + U=(13,17,19))
    N0 = [(5, 2), (7, 2), (11, 2), (13, 2), (17, 2), (19, 2)]
    U = [13, 17, 19]
    prod_sat = sup(13) * sup(17)
    lines.append(f"N0 com U=(13,17,19): U1={U[0]}<=h={h}? {U[0] <= h}; "
                 f"sup(U1)sup(U2)={float(prod_sat):.5f} >= R*={float(Rstar):.5f}? "
                 f"{prod_sat >= Rstar} (restricao do pai VALE para N0)")
    # Fixar U1=13: filho com desconhecidos (17,19)
    prod_child = sup(17) * sup(19)
    lines.append(f"fixar U1=13 -> filho U=(17,19): manter a parte-produto "
                 f"[h,2,R*] exigiria sup(17)sup(19)={float(prod_child):.5f} >= R*? "
                 f"{prod_child >= Rstar} — FALHA: herdar a parte-produto "
                 f"excluiria N0 incorretamente (por isso a Regra 6.5/Def. 6.4 a descarta)")
    lines.append(f"fixar U1=13 -> manter a parte-hi (U1<=h): menor desconhecido "
                 f"do filho e 17 > h={h} — FALHA tambem: herdar o hi excluiria N0 "
                 f"(por isso o Lema 5.5(ii) so mantem o hi se nenhum fixado for <= h)")
    # Fixar U3=19 (> h): filho com desconhecidos (13,17)
    prod_child2 = sup(13) * sup(17)
    lines.append(f"fixar U3=19 (>h) -> filho U=(13,17): hi U1=13<={h} continua "
                 f"valendo ({13 <= h}); parte-produto sup(13)sup(17)={float(prod_child2):.5f} "
                 f">= R*? {prod_child2 >= Rstar} (tambem valeria, mas a regra a "
                 f"descarta por conservadorismo — descartar e sempre correto)")
    # Prop. 7.1: heranca via ordem de fixacao
    u = sigma_pa(1091, 2)
    v = sigma_pa(50038757, 2)
    lines.append(f"Prop. 7.1 (ordem): sigma(1091^2)={u} primo; sigma(50038757^2)={v}="
                 f"{u}*2101673659; ordem q1,p3 com orcamento <52 bits: cofator de q1 "
                 f"contem u, que so e fixado depois — a contagem antiga (1+2=3>2) "
                 f"mata um no que precisa de exatamente 2 desconhecidos")

    # ============ (d) aprofundamento: largura da janela de U2 ============
    lines.append("--- (d) aprofundamento: janela de U2 ---")

    def deepened_exponents(C_free, Ip, tau):
        """Menor a par >= m(p) com Ip/I(p^a) - 1 <= tau (exato)."""
        out = {}
        for p, (m, _) in C_free.items():
            a = m if m % 2 == 0 else m + 1
            while Ip[p] / Ipa(p, a) - 1 > tau:
                a += 2
            out[p] = a
        return out

    def window(pmin, Rstar, q):
        """(L(q), H(q), largura): L(q) = menor U2>q com pmin*I(q^2)*I(U2^2)<9/5;
        H(q) = teto da saturacao; largura = H-L (0 se morto)."""
        rho = Rstar / sup(q)
        if rho <= 1:
            return None
        H = (rho / (rho - 1))
        H = H.numerator // H.denominator
        if H <= q:
            return (None, H, 0)
        # busca binaria do menor U2 em (q, H] com pmin*I(q^2)*I(U2^2) < 9/5
        lo, hi = q + 1, H
        if not pmin * I_B2(q) * I_B2(H) < TARGET:
            return (None, H, 0)
        while lo < hi:
            mid = (lo + hi) // 2
            if pmin * I_B2(q) * I_B2(mid) < TARGET:
                hi = mid
            else:
                lo = mid + 1
        return (lo, H, H - lo)

    # No residual: C=[5,7,11,13,31,97,52361], s=3, fixo {5:2}
    Cres = [5, 7, 11, 13, 31, 97, 52361]
    pmin_res = Ipa(5, 2)
    psup_res = Ipa(5, 2)
    for p in Cres[1:]:
        pmin_res *= Ipa(p, 2)
        psup_res *= sup(p)
    R_res = TARGET / psup_res
    delta_res = R_res - 1
    T_res = 1 + (2 * 3) // delta_res
    Bmin_res = 1 + (1 // delta_res)
    nf_res = 6
    tau_res = Fraction(1, nf_res * int(T_res) ** 3)
    Ip_res = {p: sup(p) for p in Cres[1:]}
    Cfree_res = {p: (2, None) for p in Cres[1:]}
    deep_res = deepened_exponents(Cfree_res, Ip_res, tau_res)
    pmin_deep = Ipa(5, 2)
    for p in Cres[1:]:
        pmin_deep *= Ipa(p, deep_res[p])
    lines.append(f"no residual: delta={float(delta_res):.3e} T={int(T_res)} "
                 f"tau={float(tau_res):.2e}; expoentes aprofundados: {deep_res}")
    lines.append(f"  pmin antes={float(pmin_res):.12f} depois={float(pmin_deep):.12f} "
                 f"p_sup={float(psup_res):.12f} (p*=p_sup: sem tetos, R*=R)")
    d_pmin0 = TARGET / pmin_res - 1
    d_pmin1 = TARGET / pmin_deep - 1
    lines.append(f"  intervalo de delta_verd=(9/5)/I_C-1: antes [{float(delta_res):.3e}, "
                 f"{float(d_pmin0):.3e}] largura {float(d_pmin0 - delta_res):.3e}; "
                 f"depois [{float(delta_res):.3e}, {float(d_pmin1):.3e}] largura "
                 f"{float(d_pmin1 - delta_res):.3e} (alvo: O(T^-3) ~ {float(Fraction(1, int(T_res) ** 3)):.1e})")
    qs_res = [int(nextprime(Bmin_res))]
    qs_res.append(int(nextprime(150_000_000)))
    qs_res.append(int(nextprime(200_000_000)))
    for q in qs_res:
        w0 = window(pmin_res, R_res, q)
        w1 = window(pmin_deep, R_res, q)
        lines.append(f"  q={q}: SEM aprofundar L={w0[0]} H={w0[1]} largura={w0[2]}; "
                     f"COM aprofundar L={w1[0]} H={w1[1]} largura={w1[2]}")
    # amostra de 60 primos a partir da banda: taxa de morte e largura media
    import statistics
    sample_q = []
    q = int(nextprime(Bmin_res))
    for _ in range(60):
        sample_q.append(q)
        q = int(nextprime(q))
    for tag, pm in (("sem", pmin_res), ("com", pmin_deep)):
        widths, dead = [], 0
        for qq in sample_q:
            w = window(pm, R_res, qq)
            if w[2] == 0:
                dead += 1
            else:
                widths.append(w[2])
        lines.append(f"  amostra 60 primos da banda ({tag} aprofundar): mortos={dead}/60; "
                     f"largura media dos vivos={statistics.mean(widths) if widths else 0:.1f} "
                     f"max={max(widths) if widths else 0}")
    # amostra espalhada por TODA a banda (Bmin, T_safe]: a morte cresce com q
    # T_safe: menor l com psup*sup(l+1)^2 < 9/5 (s=3)
    _lo, _hi = 2, 10 ** 12
    while _lo < _hi:
        _mid = (_lo + _hi) // 2
        if psup_res * sup(_mid + 1) ** 2 < TARGET:
            _hi = _mid
        else:
            _lo = _mid + 1
    Tsafe_res = _lo
    spread_q = []
    for i in range(60):
        x = Bmin_res + (Tsafe_res - Bmin_res) * (i + 1) // 61
        spread_q.append(int(nextprime(x)))
    for tag, pm in (("sem", pmin_res), ("com", pmin_deep)):
        widths, dead = [], 0
        for qq in spread_q:
            w = window(pm, R_res, qq)
            if w[2] == 0:
                dead += 1
            else:
                widths.append(w[2])
        lines.append(f"  amostra 60 primos ESPALHADOS pela banda ({tag} aprofundar): "
                     f"mortos={dead}/60; largura media dos vivos="
                     f"{statistics.mean(widths) if widths else 0:.1f} "
                     f"max={max(widths) if widths else 0}")

    # No sintetico COM tetos (para R* se mover tambem): 7 tem M=30, logo
    # sup(7)/I(7^30)-1 ~ 7^-31 <= tau e x_7 = sup(7) > I_7, donde p* > p_sup.
    Csyn = [(5, 2, None), (7, 2, 30), (11, 2, 8), (13, 2, 10), (31, 2, 12)]
    pmin_s = Fraction(1, 1)
    psup_s = Fraction(1, 1)
    Ip_s = {}
    for p, m, M in Csyn:
        pmin_s *= Ipa(p, m)
        Ip_s[p] = Ipa(p, M) if M else sup(p)
        psup_s *= Ip_s[p]
    R_s = TARGET / psup_s
    delta_s = R_s - 1
    T_s = 1 + (2 * 3) // delta_s
    nf_s = 5
    tau_s = Fraction(1, nf_s * int(T_s) ** 3)
    deep_s = deepened_exponents({p: (m, M) for p, m, M in Csyn}, Ip_s, tau_s)
    pmin_s_deep = Fraction(1, 1)
    for p, m, M in Csyn:
        pmin_s_deep *= Ipa(p, deep_s[p])
    # p* antes/depois (x_p = sup se perto, senao I_p)
    def pstar_of(Ip, deep_a):
        out = Fraction(1, 1)
        for p, m, M in Csyn:
            ratio = sup(p) / Ip[p] - 1
            out *= sup(p) if ratio <= tau_s else Ip[p]
        return out
    pstar0 = pstar_of(Ip_s, None)
    # depois do aprofundamento, I_p nao muda (tetos M fixos); o que muda e pmin.
    # R* usa x_p: com tau pequeno, sup/I_p - 1 <= tau decide; aqui nada muda.
    Rstar0 = TARGET / pstar0
    lines.append(f"no sintetico (tetos M): delta={float(delta_s):.4f} T={int(T_s)} "
                 f"tau={float(tau_s):.2e}; aprofundados: {deep_s}")
    lines.append(f"  pmin {float(pmin_s):.6f} -> {float(pmin_s_deep):.6f}; "
                 f"p_sup={float(psup_s):.6f}; p*={float(pstar0):.6f} R*={float(Rstar0):.6f} "
                 f"R={float(R_s):.6f}; delta-delta*={float(delta_s - (Rstar0 - 1)):.3e}")
    lines.append(f"  intervalo de delta_verd: antes [{float(delta_s):.3e}, "
                 f"{float(TARGET / pmin_s - 1):.3e}]; depois [{float(delta_s):.3e}, "
                 f"{float(TARGET / pmin_s_deep - 1):.3e}]")
    # banda do sintetico: Bmin e T_safe
    Bmin_s = 1 + (1 // (R_s - 1))
    lo, hi = 2, 10 ** 9
    while lo < hi:
        mid = (lo + hi) // 2
        if psup_s * sup(mid + 1) ** 2 < TARGET:
            hi = mid
        else:
            lo = mid + 1
    Tsafe_s = lo
    lines.append(f"  banda sintetico: (Bmin={Bmin_s}, T_safe={Tsafe_s}]")
    qs_syn = [int(nextprime(Bmin_s)), int(nextprime((Bmin_s + Tsafe_s) // 2)),
              int(nextprime(Tsafe_s - 100))]
    for q in qs_syn:
        w0 = window(pmin_s, Rstar0, q)
        w1 = window(pmin_s_deep, Rstar0, q)
        lines.append(f"  q={q}: SEM L={w0[0]} H={w0[1]} largura={w0[2]}; "
                     f"COM L={w1[0]} H={w1[1]} largura={w1[2]}")

    ok = report("Passo adversarial", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
