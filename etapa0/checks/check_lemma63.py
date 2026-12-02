"""Checagem por forca bruta — Lema 6.3 (tetos do caso nao saturado).

L_1 = T, L_{t+1} = 1 + 2(s-t)*m* * prod_{i<=t} L_i; todo amigo nao
saturado satisfaz U_i <= L_i.

Metodo: alvo generalizado tau0 = I(N0) no lugar de 9/5 (secao 10 do
artigo: o lema vale para qualquer alvo). Enumerar N0 pequenos
(primos <= 31, expoentes {2,4}, omega 4..5) e todos os cortes
(C, desconhecidos) com s >= 3. Para cada instancia com R* > 1:
  - classificar saturado / nao saturado por prod_{i<s} sup(U_i) >= R*;
  - se nao saturado, verificar U_i <= L_i para todo i;
  - verificar o passo indutivo (6.1) com os U verdadeiros:
        U_{t+1} < 1 + 2(s-t)*m* * prod_{i<=t} U_i;
  - verificar que a inducao com L_i domina: dado U_i <= L_i (i<=t),
    o lado direito de (6.1) com L_i e >= o com U_i (logo U_{t+1} <= L_{t+1});
  - verificar R* <= R < 2 e R*_t <= R* no passo 1 da prova.
A escolha de x_p segue o artigo: x_p = sup(p) se sup(p)/I_p - 1 <= tau,
tau = 1/(nf*T^3), senao x_p = I_p.
"""
import itertools
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import Ipa, sup, index_of, primes_upto, report

SMALL = [p for p in primes_upto(31) if p >= 5]


def all_N0():
    out = []
    for k in (4, 5):
        for ps in itertools.combinations(SMALL, k):
            if ps[0] != 5:
                continue
            for exps in itertools.product([2, 4], repeat=k):
                out.append(list(zip(ps, exps)))
    return out


def main():
    failures = []
    lines = []
    n_inst = 0
    n_rstar_le1 = 0
    n_sat = 0
    n_unsat = 0
    n_unsat_viol = 0
    worst_ratio = Fraction(0, 1)
    worst_case = None
    n_step61 = 0
    n_induction = 0

    for N0 in all_N0():
        tau0 = index_of(N0)
        omega = len(N0)
        # cortes: C = subconjunto contendo o 5, s = omega - |C| >= 3
        idx = list(range(omega))
        for rC in range(1, omega - 2):
            for cidx in itertools.combinations(idx, rC):
                if 0 not in cidx:
                    continue
                C = [N0[i] for i in cidx]
                U = [N0[i] for i in idx if i not in cidx]
                s = len(U)
                # variante: conhecidos livres sem teto (pmin com piso 2, psup com sup)
                # e variante fixos (pmin = I_C). Testamos as duas.
                for variant in ("free", "fixed"):
                    if variant == "free":
                        pmin = Fraction(1, 1)
                        psup = Fraction(1, 1)
                        for p, a in C:
                            pmin *= Ipa(p, 2)
                            psup *= sup(p)
                        Ip = {p: sup(p) for p, a in C}
                    else:
                        # primo fixo: I_p = I(p^{F(p)}) (artigo, secao 3.2) —
                        # p_sup usa I_p, NAO sup(p).
                        pmin = index_of(C)
                        psup = index_of(C)
                        Ip = {p: Ipa(p, a) for p, a in C}
                    if not psup < tau0:
                        continue
                    R = tau0 / psup
                    if not R < 2:
                        failures.append(f"6.3 R>=2 N0={N0} C={C}")
                    delta = R - 1
                    if delta <= 0:
                        continue
                    T = 1 + (2 * s) // delta
                    U1 = U[0][0]
                    if not U1 <= T:
                        failures.append(f"6.3 U1>T N0={N0} C={C} U1={U1} T={T}")
                    nf = len(C)
                    tau_deep = Fraction(1, nf * T ** 3) if T > 0 else Fraction(1, 1)
                    # x_p e R*
                    pstar = Fraction(1, 1)
                    for p, a in C:
                        if sup(p) / Ip[p] - 1 <= tau_deep:
                            pstar *= sup(p)
                        else:
                            pstar *= Ip[p]
                    if not pstar >= psup:
                        failures.append(f"6.3 p*<psup N0={N0} C={C}")
                    Rstar = tau0 / pstar
                    if Rstar <= 1:
                        n_rstar_le1 += 1
                        continue
                    n_inst += 1
                    if not Rstar <= R:
                        failures.append(f"6.3 R*>R N0={N0} C={C}")
                    nstar, mstar = Rstar.numerator, Rstar.denominator
                    # saturacao
                    prod_sat = Fraction(1, 1)
                    for p, a in U[:-1]:
                        prod_sat *= sup(p)
                    saturated = prod_sat >= Rstar
                    # tetos L_i
                    L = [None] * (s + 1)  # 1-indexado
                    L[1] = T
                    for t in range(1, s):
                        prodL = Fraction(1, 1)
                        for i in range(1, t + 1):
                            prodL *= L[i]
                        L[t + 1] = 1 + 2 * (s - t) * mstar * prodL
                    if saturated:
                        n_sat += 1
                        continue
                    n_unsat += 1
                    # passo 1 da prova: R*_t > 1 para todo t < s
                    for t in range(1, s):
                        prod_t = Fraction(1, 1)
                        for p, a in U[:t]:
                            prod_t *= sup(p)
                        Rt = Rstar / prod_t
                        if not Rt > 1:
                            failures.append(f"6.3 Rt<=1 N0={N0} C={C} t={t}")
                        if not Rt <= Rstar:
                            failures.append(f"6.3 Rt>R* N0={N0} C={C} t={t}")
                    # (6.1) com os U verdadeiros + tetos
                    for t in range(1, s):
                        prodU = Fraction(1, 1)
                        for p, a in U[:t]:
                            prodU *= p
                        rhs_U = 1 + 2 * (s - t) * mstar * prodU
                        n_step61 += 1
                        if not U[t][0] < rhs_U:
                            failures.append(f"6.3 (6.1) N0={N0} C={C} t={t} "
                                            f"U={U[t][0]} rhs={rhs_U}")
                            n_unsat_viol += 1
                        # inducao: se U_i <= L_i (i<=t), entao rhs com L domina
                        prodL = Fraction(1, 1)
                        for i in range(1, t + 1):
                            prodL *= L[i]
                        rhs_L = 1 + 2 * (s - t) * mstar * prodL
                        if not rhs_L == L[t + 1]:
                            failures.append("6.3 L[t+1] != rhs_L (erro interno)")
                        # dominancia: prodU <= prodL se U_i<=L_i para i<=t
                        ok_ind = all(U[i - 1][0] <= L[i] for i in range(1, t + 1))
                        if ok_ind:
                            n_induction += 1
                            if not rhs_U <= rhs_L:
                                failures.append(f"6.3 inducao N0={N0} C={C} t={t}")
                    for i in range(1, s + 1):
                        if not U[i - 1][0] <= L[i]:
                            failures.append(f"6.3 U_i>L_i N0={N0} C={C} i={i} "
                                            f"U={U[i-1][0]} L={L[i]}")
                            n_unsat_viol += 1
                        r = Fraction(U[i - 1][0], 1) / L[i]
                        if r > worst_ratio:
                            worst_ratio, worst_case = r, (N0, C, i, U[i - 1][0], L[i])
    lines.append(f"{n_inst} instancias com R*>1 ({n_rstar_le1} com R*<=1 descartadas); "
                 f"saturadas: {n_sat}; nao saturadas: {n_unsat}")
    lines.append(f"(6.1) verificada em {n_step61} passos; inducao L domina em {n_induction} passos; "
                 f"violacoes U_i>L_i: {n_unsat_viol}")
    lines.append(f"maior razao U_i/L_i (nao saturado) = {float(worst_ratio):.4f} em {worst_case}")

    # ---- instancias saturadas construidas + limiar de saturacao ----
    # Saturacao exige U_s >> U_i (o premio sup/I e de terceira ordem, enquanto
    # o ultimo desconhecido contribui ~1/U_s). Construcao: C={5} fixo a=2,
    # U1=101, U2=1009, U3 variando. O limiar t* e o maior inteiro U3 com
    # sup(U1)sup(U2) < R*(U3) = I(U1^2)I(U2^2)I(U3^2) (p*=p_sup aqui).
    from sympy import nextprime as _np
    psup_sat = Ipa(5, 2)
    prod12 = sup(101) * sup(1009)
    base12 = Ipa(101, 2) * Ipa(1009, 2)

    def Rstar_U3(U3):
        return base12 * Ipa(U3, 2)

    lo, hi = 10 ** 5, 10 ** 8
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if prod12 < Rstar_U3(mid):
            lo = mid
        else:
            hi = mid - 1
    tstar = lo
    # varredura de primos ao redor do limiar
    n_sat_c = 0
    n_unsat_c = 0
    flips = []
    prev = None
    U3 = int(_np(tstar - 3000))
    for _ in range(600):
        U3 = int(_np(U3))
        if U3 > tstar + 3000:
            break
        sat = prod12 >= Rstar_U3(U3)
        if sat:
            n_sat_c += 1
        else:
            n_unsat_c += 1
        if prev is not None and sat != prev[1]:
            flips.append((prev[0], U3))
        prev = (U3, sat)
        # do lado nao saturado, verificar U_i <= L_i (s=3, m* = denom(R*))
        if not sat:
            Rstar = Rstar_U3(U3)
            s = 3
            delta = Rstar - 1
            T = 1 + (2 * s) // delta
            mstar = Rstar.denominator
            L1 = T
            L2 = 1 + 2 * (s - 1) * mstar * L1
            L3 = 1 + 2 * (s - 2) * mstar * L1 * L2
            for Ui, Li in ((101, L1), (1009, L2), (U3, L3)):
                if not Ui <= Li:
                    failures.append(f"6.3 saturacao-limiar U={Ui} > L={Li}")
    lines.append(f"saturadas construidas (U1=101, U2=1009): limiar exato t*={tstar}; "
                 f"primos ao redor: {n_sat_c} saturados, {n_unsat_c} nao saturados; "
                 f"viradas de classificacao: {flips} (esperado: exatamente 1, no limiar)")
    if n_sat_c == 0 or n_unsat_c == 0:
        failures.append("6.3 nenhuma instancia saturada (ou nenhuma nao saturada) "
                        "na varredura do limiar")
    if len(flips) != 1:
        failures.append(f"6.3 classificacao virou {len(flips)} vezes (esperado 1)")

    ok = report("Lema 6.3 (tetos L_i)", lines, failures)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
