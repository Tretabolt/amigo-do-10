#!/usr/bin/env python3
"""Etapa 1 — Prop. 4.1 (teto de expoente) e o TESTE FORTE D1.

Portado da Etapa 0 (checks/check_prop41.py, implementacao propria
direta do enunciado do artigo, secoes 2 e 4). O teto e usado pelo
certifier (Regra 6.5, resolucao s=1, enumeracao s=2), e o teste
forte D1 roda CONTRA as mesmas funcoes que o certifier usa: ele
enumera configuracoes (r, C, q, a_q) com os primos primitivos
exibidos e refuta as 3 variantes erradas (V1: s-1 -> s-2 nos
desconhecidos; V2: s -> s-1 nos livres conhecidos; V3: ambas).
Se D1 nao matar alguma variante, o teto NAO pode ser usado — o
certifier se recusa a rodar (ver cert.py).

Aplicacao do achado 2 da Etapa 0 (secao 10): o teto LITERAL do
artigo e falso em N arbitrario; aqui so se usa o teto com
P = C u {3} e c_r = 1 se r = 5, 0 senao, i.e. o teto do programa
para tau = 9/5 (que coincide com o teto generalizado A_tau para
tau = 9/5). Nunca o teto literal em N arbitrario.
"""
import sys

from sympy import factorint, n_order, primerange

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import sigma_pa, vr

_MT_CACHE = {}


def m_t(r, t):
    """m_t(r) = min_{2<=y<=r-1} y^{r^{t-1}} mod r^t (nivel de Wieferich).

    CUSTO: varre todos os y — inviavel para r grande (primos
    desconhecidos ~1e10). Usado so em diagnosticos/testes; o
    certifier usa omega_r (saida antecipada) e nunca chama isto
    para r grande.
    """
    key = (r, t)
    if key not in _MT_CACHE:
        _MT_CACHE[key] = min(pow(y, r ** (t - 1), r ** t) for y in range(2, r))
    return _MT_CACHE[key]


_LIMITE_SCAN_MT = 200000  # scan exato para r <= 200002; acima, None -> 40


_MT_LE_CACHE = {}  # (r, t) -> [L_true_max, L_false_min]: m_t <= L e
# monotono em L, logo True para L >= L_true_max e False para
# L <= L_false_min. Os L dos filhos da listagem diferem em ~1e-8
# (so o q muda), entao apos o primeiro filho quase tudo acerta
# o cache — exato, sem recomputar o scan.


def m_t_le(r, t, L):
    """True se m_t(r) <= L, False se > L, None se indeterminado.

    Basta UM y com y^{r^{t-1}} mod r^t <= L. Varre y a partir de 2.
    Atalho exato: v_y = y^{r^{t-1}} mod r^t satisfaz v_y = y (mod r);
    se L < r, entao v_y <= L < r forca v_y = y <= L, logo basta
    testar y em [2, L] (no maximo L valores).
    OrCAMENTO: se _LIMITE_SCAN_MT valores forem testados sem nenhum
    <= L, devolve None (indeterminado). O chamador (omega_r) trata
    None como superestimativa segura (ver omega_r). Para r pequeno
    (D1, r <= 31) o scan e sempre exato.
    """
    key = (r, t)
    ent = _MT_LE_CACHE.get(key)
    if ent is not None:
        if ent[0] is not None and L >= ent[0]:
            return True
        if ent[1] is not None and L <= ent[1]:
            return False
    res = _m_t_le_scan(r, t, L)
    if res is True:
        if ent is None:
            _MT_LE_CACHE[key] = [L, None]
        elif ent[0] is None or L > ent[0]:
            ent[0] = L
    elif res is False:
        if ent is None:
            _MT_LE_CACHE[key] = [None, L]
        elif ent[1] is None or L < ent[1]:
            ent[1] = L
    return res


def _m_t_le_scan(r, t, L):
    e = r ** (t - 1)
    mod = r ** t
    # Corte de custo: o pow cresce com t (expoente/modulo ~t*log2 r
    # bits); para r > 2000 e t > 8, um scan completo custaria
    # segundos por t e dezenas de segundos no total. Devolve None
    # (omega_r vira a superestimativa segura max(40, 2+log_r(L)),
    # que para L grande e quase exata: omega_r ~ 1+log_r(L)).
    if r > 2000 and t > 8:
        return None
    if L < r and L <= _LIMITE_SCAN_MT:
        # Atalho exato (so quando L e pequeno): v_y = y (mod r), logo
        # v_y <= L < r forca v_y = y <= L; basta testar y em [2, L].
        for y in range(2, L + 1):
            if pow(y, e, mod) <= L:
                return True
        return False
    # Limite do scan. Custo de cada pow ~ 0,2 us * t * bitlen(r)
    # (overhead do big-int domina); o scan sai cedo quando ha hit
    # (L grande), e so varre tudo quando nao ha hit. Para t <= 2 o
    # scan completo e barato (r <= 200002: <= 0,3 s no pior caso;
    # r maior: 2000 ou 50 valores). Para t >= 3 o pow fica caro
    # (expoente/modulo ~t*log2 r bits) e o limite escala com
    # 1/(t*bitlen) para um teto de ~20 ms por chamada. Esgotou,
    # devolve None (omega_r vira max(40, 2+log_r(L)),
    # superestimativa segura). Pre-computa e/mod.
    if t <= 2:
        if r <= 200002:
            limite = r - 2
        elif r <= 10 ** 6:
            limite = 2000
        else:
            limite = 50
    else:
        if r <= 200002:
            limite = r - 2
        else:
            limite = 2000
        limite = max(10, min(limite, 100000 // (t * max(1, r.bit_length()))))
    for i, y in enumerate(range(2, r)):
        if pow(y, e, mod) <= L:
            return True
        if i >= limite:
            return None
    return False


# ---------------------------------------------------------------------------
# omega_r — EXATO por levantamento + TETO PROVADO (correcao 2026-12-02)
# ---------------------------------------------------------------------------
# O que matou as corridas do lado (b) e da familia (2026-12-01):
# omega_r(7, L) com L de 853 digitos — o scan ingenuo (m_t_le) esgotou
# o limite em t=1000 e levantou RuntimeError. O teto antigo
# max(40, 2+log_r(L)) NAO E PROVADO (nada garante que fique acima do
# valor real) e nao pode sustentar um certificado que "recusa antes
# de mentir". O conserto e hibrido:
#
#   (1) EXATO por levantamento (r pequeno): a_{t+1} = a_t^r mod r^{t+1}
#       (levantamento de Hensel das raizes de Teichmuller). Os residuos
#       sao nao-decrescentes em t, logo um y com a_t > L nunca mais
#       volta — e o primeiro t sem sobreviventes e omega_r. Custo
#       ~ r * omega_r pows modulares. Diferencial contra o scan
#       ingenuo: 0 divergencias (135 casos). Caso do crash: 1010 em
#       0.23 s (o ingenuo levava 30.6 s e morria no cap 1000).
#
#   (2) TETO PROVADO (r grande ou custo alto): U = Phi(r) *
#       (floor_log_r(L+1) + 1) >= omega_r. Lema (teto Phi): seja
#       x = m_t(r) a menor raiz de Teichmuller mod r^t; x tem ordem
#       d | r-1, d >= 2, logo Phi_d(x) == 0 (mod r^t) e Phi_d(x) != 0,
#       donde Phi_d(x) >= r^t; como |Phi_d(x)| <= (x+1)^{phi(d)},
#       x >= r^{t/phi(d)} - 1 >= r^{t/Phi} - 1. Se m_t(r) <= L entao
#       t <= Phi * log_r(L+1) < U. (Phi(r) = max{phi(d) : d|r-1, d>=2}
#       <= r-2; para r > 10^6 usa-se o crudo r-2, sem fatorar r-1.)
#       Verificacao: 224 checagens (lema + teto), 0 falhas.
#
# NUNCA se devolve estimativa nao provada no caminho de certificacao.
# O teto U e ~Phi vezes maior que o valor real (~r/2 vezes para r
# grande) — por isso o passo s=2 ganhou guardas de alvo (ver cert.py):
# sem elas, um A enorme faria a enumeracao explodir. O valor exato
# (levantamento) e usado sempre que o custo estimado cabe no orcamento.

def _phi_max_divisor(r):
    """Phi(r) = max{phi(d) : d | r-1, d >= 2}, para r primo."""
    if r <= 2:
        return 1
    from sympy import factorint
    fac = factorint(r - 1)
    divs = [1]
    for p, e in fac.items():
        cur, pw = [], 1
        for _ in range(e + 1):
            cur += [d * pw for d in divs]
            pw *= p
        divs = cur
    best = 1
    for d in divs:
        if d >= 2:
            ph = d
            for p in factorint(d):
                ph = ph // p * (p - 1)
            best = max(best, ph)
    return best


def teto_omega_r(r, L):
    """Teto PROVADO para omega_r(r, L) (Lema do teto Phi)."""
    if L < 2 or r <= 2:
        return 1
    if r <= 10 ** 8:
        phi = _phi_max_divisor(r)
    else:
        phi = r - 2  # Phi(r) <= r-2 sempre; evita fatorar r-1 enorme
    return phi * (floor_log_r(L + 1, r) + 1)


def _omega_r_exato(r, L, U):
    """omega_r exato por levantamento COM descarte por L (referencia /
    cross-check; usado pelo teste diferencial). O caminho de producao
    usa _omega_r_seq (sequencia em cache), que nao descarta por L."""
    if L < 2 or r <= 2:
        return 1
    res = {y: y for y in range(2, r)}  # a_1^(y) = y
    t = 1
    while True:
        mod = r ** (t + 1)
        novo = {}
        for y, a in res.items():
            b = pow(a, r, mod)
            if b <= L:
                novo[y] = b
        if not novo:
            return t
        res = novo
        t += 1
        if t > U:
            raise RuntimeError(
                f"omega_r: levantamento passou do teto provado "
                f"r={r} L={L} t={t} U={U}")


def _omega_r_seq(r, L, U):
    """omega_r exato via sequencia m_t(r) em cache (levantamento sem
    descarte por L). Os residuos a_t^(y) nao dependem de L: levantam-se
    uma vez por r e a sequencia m_1, m_2, ... serve para todos os L.
    Estende a sequencia ate m_t > L; omega e o maior t com m_t <= L.
    Guarda: t nao passa de U (teto provado para este L)."""
    if L < 2 or r <= 2:
        return 1
    ent = _SEQ.get(r)
    if ent is None:
        ent = [list(range(2, r)), [2], 1]  # residuos a_1, m=[m_1], t=1
        _SEQ[r] = ent
    res, m, t = ent
    while m[-1] <= L:
        if t > U:
            raise RuntimeError(
                f"omega_r: sequencia passou do teto provado "
                f"r={r} L={L} t={t} U={U}")
        mod = r ** (t + 1)
        res = [pow(a, r, mod) for a in res]
        m.append(min(res))
        t += 1
    ent[0], ent[1], ent[2] = res, m, t
    omega = 0
    for i, v in enumerate(m):
        if v <= L:
            omega = i + 1
        else:
            break
    return omega


# Orcamento do levantamento, em pows modulares estimados
# (r * (floor_log_r(L+1)+1)). Um pow custa ~10-50 us; 5*10^7 pows sao
# ~2-6 min no pior caso (r~10^6, L~10^66: 1.2*10^7 pows, ~84 s;
# r=52361, L~10^852: 9.5*10^6 pows, ~6-15 min pelos digitos grandes).
# Acima disso, usa-se o teto provado U (nunca estimativa). O orcamento
# e alto porque o teto U e frouxo demais para o DFS do passo s=2:
# um A de milhoes faz o DFS enumerar expoentes ate A, fatorando
# sigma(p^a) com milhares de digitos a cada passo (o caso C do teste
# de plantados travava assim: A=12.000.018 para r=1000003, L2 de 67
# digitos, custo 1.2*10^7 pows — logo acima do orcamento antigo de
# 10^7). O passo de regiao precisa do valor exato para r <= 52361
# (senao A explode e ele enumera milhoes de filhos) — por isso o
# orcamento e alto; o teto U so e atingido para r grande, onde as
# guardas de alvo do passo s=2 seguram o custo.
# A sequencia m_t(r) e cacheada por r (_SEQ): o levantamento de um
# dado r e pago UMA vez (ate o maior t pedido) e serve para todos
# os L — sem isso, r~10^6 custava ~35 s POR (r, L) (e o teste de
# plantados, com 4 primos ~10^6, passava de 17 min). O cache de
# residuos e uma lista (memoria ~36 bytes por y; r <= 2*10^6).
_CUSTO_MAX_LEVANTAMENTO = 5 * 10 ** 7
_R_MAX_SEQUENCIA = 2 * 10 ** 6


_OMEGA_CACHE = {}
_SEQ = {}


def omega_r(r, L):
    """omega_r(r, L) = max{t >= 1 : m_t(r) <= L}.
    Hibrido: EXATO por levantamento (sequencia m_t em cache por r)
    quando o custo estimado r*(floor_log_r(L+1)+1) cabe no orcamento
    e r <= 2*10^6; TETO PROVADO U (teto_omega_r) caso contrario.
    Nunca estimativa. Memoizado por (r, L)."""
    if L < 2 or r <= 2:
        return 1
    key = (r, L)
    if key in _OMEGA_CACHE:
        return _OMEGA_CACHE[key]
    U = teto_omega_r(r, L)
    custo = r * (floor_log_r(L + 1, r) + 1)
    if custo <= _CUSTO_MAX_LEVANTAMENTO and r <= _R_MAX_SEQUENCIA:
        v = _omega_r_seq(r, L, U)
    else:
        v = U
    _OMEGA_CACHE[key] = v
    return v


def ordem_impar(q, r):
    """True se ord_r(q) e impar, SEM fatorar r-1: ord_r(q) | r-1 e
    impar sse ord_r(q) | m (m = parte impar de r-1) sse
    q^m == 1 (mod r). Uma unica potencia modular — instantaneo
    mesmo para r ~ 1e130, onde n_order do sympy travaria
    fatorando r-1 (foi o gargalo do no 13^40/7^130 do lado (b),
    425 s num unico teto_expoente). Verificado por diferencial
    contra n_order (0 divergencias, r < 500)."""
    m = r - 1
    while m % 2 == 0:
        m //= 2
    return pow(q, m, r) == 1


def w_r(q, r):
    """w_r(q) = v_r(q^{r-1} - 1), por potencias MODULARES (nunca
    constroi q^{r-1} inteiro, que teria ~1e5 digitos para r ~ 5e4).
    v_r(x) = max{k: r^k | x}; r^k | q^{r-1}-1 sse
    pow(q, r-1, r^k) == 1. Sobe k ate falhar."""
    k = 1
    while True:
        if pow(q, r - 1, r ** k) != 1:
            return k - 1
        k += 1
        if k > 1000:
            raise RuntimeError(f"w_r sem teto q={q} r={r}")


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
    """Teto A da Prop. 4.1. C: primos conhecidos (inclui r).
    fixed: {q: expoente}. free: livres conhecidos (sem teto).
    freeM: {q: M(q)}. U: desconhecidos; L: tetos L_i (mesma ordem).
    variant: 'correct' | 'V1' | 'V2' | 'V3'. None se degenerada."""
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
        elif ordem_impar(q, r):
            beta = w_r(q, r) + lq
        else:
            beta = 0
        A += beta
    c_unk = s - 2 if (variant in ("V1", "V3") and s >= 2) else s - 1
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


def teto_expoente(no, r, L):
    """Teto A da Prop. 4.1 (generalizado, secao 10) para o primo r no
    no `no`, com tetos L_i (lista de s inteiros). P_extra = primos de
    num(alvo), c_r = -v_r(alvo). Para alvo = 9/5 isto coincide
    EXATAMENTE com o teto do programa (P_extra = {3}, c_5 = 1) —
    verificado na Etapa 0 (o teto literal do artigo e falso em N
    arbitrario; o generalizado e teorema). Devolve int; levanta
    RuntimeError se degenerar."""
    from nucleo import vr as _vr
    C = list(no.C)
    fixed = {q: a for q, a in no.fixos.items()}
    free = [q for q in C if q not in fixed]
    U = [None] * no.s
    extra = set(no.primos_num_alvo())
    c_r = -_vr(no.alvo.numerator, r) + _vr(no.alvo.denominator, r)
    # v_r(alvo) = v_r(num) - v_r(den); c_r = -v_r(alvo)
    A = exponent_bound(r, C, fixed, free, {}, U, L, extra, c_r,
                       variant="correct")
    if A is None:
        raise RuntimeError(f"Prop. 4.1 degenerada para r={r} no {no}")
    return A


# ----------------------------------------------------------------------
# TESTE FORTE D1 (Etapa 0, check_prop41.py part_D1, portado fielmente):
# refutacao direta do Passo 2, com os primos primitivos t_i exibidos.
# ----------------------------------------------------------------------

_CAND_PRIMES = {}
_PRIMFAC_CACHE = {}


def _cand_primes_1mod(r, i, limit=3_000_000):
    """Primos <= limit que sao = 1 (mod r^i), em cache por (r, i)."""
    key = (r, i)
    if key not in _CAND_PRIMES:
        mod = r ** i
        _CAND_PRIMES[key] = [p for p in primerange(2, limit) if p % mod == 1]
    return _CAND_PRIMES[key]


def _primitive_factor(q, r, i):
    """Um primo primitivo de Phi_{r^i}(q), i.e. p | Phi_{r^i}(q) com
    ord_p(q) = r^i. i = 1: fatora Phi_r(q). i = 2: divisao por primos
    = 1 (mod r^2) ate 3.000.000, verificando a ordem. None se nao
    encontrado. Em cache."""
    key = (q, r, i)
    if key in _PRIMFAC_CACHE:
        return _PRIMFAC_CACHE[key]
    res = None
    if i == 1:
        Phi = (q ** r - 1) // (q - 1)
        for p in factorint(Phi):
            if n_order(q, p) == r:
                res = int(p)
                break
    else:
        N = (q ** (r * r) - 1) // (q ** r - 1)
        for p in _cand_primes_1mod(r, 2):
            if N % p == 0 and n_order(q, p) == r * r:
                res = int(p)
                break
    _PRIMFAC_CACHE[key] = res
    return res


def teste_forte_D1(verbose=False):
    """Roda a refutacao D1 (Etapa 0). Para cada configuracao
    (r, C, q, a_q) com j = v_r(a_q+1) >= 1, exibem-se os t_i |
    Phi_{r^i}(q) (um por nivel) e contam-se os desconhecidos a
    partir dai. Afirmacao correta: q desconhecido => j <=
    lambda(W, s-1); q conhecido => j <= lambda(W^(q), s).
    Variantes: V1 troca s-1 -> s-2; V2 troca s -> s-1.
    Devolve (ok, detalhe): ok=True se as 3 variantes foram
    refutadas e a afirmacao correta nunca falhou."""
    rs = [5, 7, 11, 13]
    small = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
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
            W = W_counts(C, r, extra={3})
            for q in small:
                if q == r or q == 3:
                    continue
                for a, j in a_cands[r]:
                    ts = []
                    ok_t = True
                    for i in range(1, j + 1):
                        t = _primitive_factor(q, r, i)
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
                        s = sum(1 for t in ts if t not in C)
                        if s < 1:
                            continue
                        Wq = W_counts(C, r, extra={3}, exclude=q)
                        lam_ok = lam(Wq, s)
                        lam_v2 = lam(Wq, s - 1)
                        stats["n"] += 1
                        if j > lam_ok:
                            stats["ok_fail"] += 1
                        if j > lam_v2:
                            stats["V2_ref"] += 1
                            if ref_ex["V2"] is None:
                                ref_ex["V2"] = (r, C, q, a, j, ts, s, lam_ok, lam_v2)
                            stats["V3_ref"] += 1
                            if ref_ex["V3"] is None:
                                ref_ex["V3"] = (r, C, q, a, j, ts, s, lam_ok, lam_v2, "via V2")
                    else:
                        s = 1 + sum(1 for t in ts if t not in C)
                        lam_ok = lam(W, s - 1)
                        lam_v1 = lam(W, s - 2)
                        stats["n"] += 1
                        if j > lam_ok:
                            stats["ok_fail"] += 1
                        if lam_v1 is not None and j > lam_v1:
                            stats["V1_ref"] += 1
                            if ref_ex["V1"] is None:
                                ref_ex["V1"] = (r, C, q, a, j, ts, s, lam_ok, lam_v1)
                            stats["V3_ref"] += 1
                            if ref_ex["V3"] is None:
                                ref_ex["V3"] = (r, C, q, a, j, ts, s, lam_ok, lam_v1, "via V1")
    ok = (stats["V1_ref"] > 0 and stats["V2_ref"] > 0
          and stats["V3_ref"] > 0 and stats["ok_fail"] == 0)
    detalhe = {"configuracoes": stats["n"],
               "ignoradas_sem_t": stats["skipped_t"],
               "falhas_correto": stats["ok_fail"],
               "refutacoes": {"V1": stats["V1_ref"],
                              "V2": stats["V2_ref"],
                              "V3": stats["V3_ref"]},
               "exemplos": ref_ex}
    if verbose:
        print("D1:", detalhe)
    return ok, detalhe
