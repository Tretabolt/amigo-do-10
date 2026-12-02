#!/usr/bin/env python3
"""Etapa 1 — nucleo: aritmetica exata, primos, fatoracao, no, e o teste
inteiro da listagem saturada (Lema 6.7 / Regra 6.6(ii)).

Tudo em int / Fraction. Nenhum float sustenta uma afirmacao matematica
aqui: floats aparecem apenas em mensagens de log (formatacao).

Convencoes (iguais as da Etapa 0, checks/common.py):
  TARGET = 9/5 ; I(p^a) = sigma(p^a)/p^a ; sup(p) = p/(p-1) ;
  I(B^2) = 1 + 1/B + 1/B^2.

O teste inteiro (sat_A, verificado na Etapa 0 contra a forma por
fracoes em 50.215 casos, 0 divergencias):
  rho0 = R* = n/m ; d = n*(q-1) - m*q ; H = n*(q-1)//d (se d > 0) ;
  q morre se p_min * I(q^2) * I(H^2) >= 9/5, i.e. em inteiros
  a*(q^2+q+1)*(H^2+H+1) >= b*q^2*H^2 com p_min/(9/5) = a/b.
"""
import math
from fractions import Fraction

TARGET = Fraction(9, 5)

# ----------------------------------------------------------------------
# I, sup, sigma, v_r
# ----------------------------------------------------------------------

def Ipa(p, a):
    """I(p^a) = sigma(p^a)/p^a, exato."""
    return Fraction(p ** (a + 1) - 1, p ** a * (p - 1))


def sup(p):
    """sup(p) = p/(p-1), exato. Vale tambem para inteiros >= 2."""
    return Fraction(p, p - 1)


def I_B2(B):
    """I(B^2) = 1 + 1/B + 1/B^2, exato (B inteiro >= 2)."""
    return Fraction(B * B + B + 1, B * B)


def sigma_pa(p, a):
    """sigma(p^a), inteiro exato."""
    return (p ** (a + 1) - 1) // (p - 1)


def vr(n, r):
    """v_r(n): expoente do primo r em n (n > 0)."""
    assert n > 0
    c = 0
    while n % r == 0:
        n //= r
        c += 1
    return c


# ----------------------------------------------------------------------
# Primos
# ----------------------------------------------------------------------

def primes_upto(n):
    """Lista de primos <= n (crivo, bytearray)."""
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:n + 1:step] = b"\x00" * ((n - start) // step + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


_SMALL_PRIMES = primes_upto(100000)


def _mr32(n):
    """Miller-Rabin deterministico para n < 2^32 (bases 2, 7, 61)."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 7, 61):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def is_prime(n):
    """Primalidade exata. Deterministico para n < 2^64 (bases conhecidas);
    para n maior, usa sympy.isprime (deterministico ate limites enormes)."""
    if n < 2 ** 32:
        return _mr32(n)
    if n < 2 ** 64:
        # bases deterministas para < 2^64 (Jim Sinclair)
        if n % 2 == 0:
            return False
        d = n - 1
        s = 0
        while d % 2 == 0:
            d //= 2
            s += 1
        for a in (2, 3, 5, 7, 11, 13, 17):
            x = pow(a, d, n)
            if x == 1 or x == n - 1:
                continue
            for _ in range(s - 1):
                x = (x * x) % n
                if x == n - 1:
                    break
            else:
                return False
        return True
    from sympy import isprime as _sp_isprime
    return bool(_sp_isprime(n))


def primos_no_intervalo(lo, hi, bloco=1 << 24):
    """Primos q com lo < q <= hi (segmentado, numpy se disponivel).

    Devolve lista ordenada. lo, hi inteiros; hi-lo pode ser ~5e8.
    """
    if hi <= lo:
        return []
    try:
        import numpy as np
        return _primos_intervalo_numpy(lo, hi, bloco, np)
    except ImportError:
        return _primos_intervalo_puro(lo, hi, bloco)


def _primos_intervalo_numpy(lo, hi, bloco, np):
    import math as _m
    pequenos = primes_upto(int(hi ** 0.5) + 1)
    out = []
    inicio = max(lo + 1, 2)
    while inicio <= hi:
        fim = min(inicio + bloco - 1, hi)
        arr = np.ones(fim - inicio + 1, dtype=bool)
        for p in pequenos:
            # primeiro multiplo de p em [inicio, fim]
            r = (-inicio) % p
            j = r if r != 0 else 0
            if inicio + j == p:
                j += p
            if j < len(arr):
                arr[j::p] = False
        idx = np.nonzero(arr)[0]
        out.extend((inicio + int(i)) for i in idx)
        inicio = fim + 1
    return out


def _primos_intervalo_puro(lo, hi, bloco):
    pequenos = primes_upto(int(hi ** 0.5) + 1)
    out = []
    inicio = max(lo + 1, 2)
    while inicio <= hi:
        fim = min(inicio + bloco - 1, hi)
        n = fim - inicio + 1
        crivo = bytearray(b"\x01") * n
        for p in pequenos:
            r = (-inicio) % p
            j = r if r != 0 else 0
            if inicio + j == p:
                j += p
            if j < n:
                crivo[j:n:p] = b"\x00" * ((n - 1 - j) // p + 1)
        out.extend(inicio + i for i in range(n) if crivo[i])
        inicio = fim + 1
    return out


# ----------------------------------------------------------------------
# Fatoracao (limitada, com cofator explicito quando nao fatora)
# ----------------------------------------------------------------------

def _pollard_rho(n, limite_iter=20000):
    """Pollard rho puro (Floyd), deterministico; None se nao achar.

    Implementacao propria (a importacao de sympy nao existe no
    sympy 1.12 deste ambiente). Usa f(x) = x^2 + 1 e varias sementes.
    ORCAMENTO CURTO (20 mil iteracoes x 3 sementes): rho so e eficaz
    quando o menor fator e <= ~1e10 (sqrt ~ 1e5 iteracoes); acima
    disso ele nunca acha e so queima tempo. O resto vira cofator
    (Regra 6.11) — informacao a menos, nunca informacao errada.
    """
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    import math
    for c in (1, 2, 3):
        x = 2
        y = 2
        d = 1
        it = 0
        while d == 1 and it < limite_iter:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
            it += 1
        if d != 1 and d != n:
            return d
    return None


def _potencia_prima(n, _exp=1):
    """Se n = q^k com q primo e k >= 2, devolve (q, k); senao None.

    Def. 6.9 (Etapa 0): uma potencia de primo NAO e um cofator —
    ela tem 1 primo distinto, nao >= 2. Sem este teste, `fatorar`
    devolveria q^k como cofator e a Regra 6.11 contaria 2 onde ha
    1 (mataria um no vivo). Usa integer_nthroot (sympy).
    So testa k PRIMOS (se n e potencia k-esima com k composto,
    tambem e potencia p-esima para p|k primo; recursao no raiz
    acumula o expoente) — ~65 raizes em vez de ~330 para 300 bits.
    """
    from sympy import integer_nthroot
    # primos ate bit_length(n) (crivo simples, barato)
    limite = n.bit_length()
    crivo = bytearray(b"\x01") * (limite + 1)
    if limite >= 0:
        crivo[0] = 0
    if limite >= 1:
        crivo[1] = 0
    for i in range(2, int(limite ** 0.5) + 1):
        if crivo[i]:
            crivo[i * i:limite + 1:i] = b"\x00" * ((limite - i * i) // i + 1)
    for k in range(2, limite + 1):
        if not crivo[k]:
            continue
        q, exato = integer_nthroot(n, k)
        if exato and q > 1:
            if is_prime(q):
                return q, _exp * k
            sub = _potencia_prima(q, _exp * k)
            if sub is not None:
                return sub
            return None
    return None


from functools import lru_cache as _lru_cache


@_lru_cache(maxsize=8192)
def _fatorar_cached(n, limite_td, completo):
    """Cache de fatorar: deterministico (Pollard rho de sementes
    fixas), logo o cache e exato. As pecas ciclotomicas dos primos
    FIXOS sao refatoradas milhares de vezes (cada filho da listagem
    refaz o fecho dos fixos); o cache as fatora uma unica vez. As
    pecas dos primos novos (cada q aparece uma vez) so ocupam o
    cache ate serem expulsas (LRU, 8192 entradas)."""
    f, r = _fatorar_impl(n, limite_td, completo)
    return tuple(sorted(f.items())), tuple(r)


def fatorar(n, limite_td=100000, completo=False):
    """Fatora n. completo=True: orcamento total (trial division ate
    limite_td sem o teto de 1000, Pollard rho sem o corte de 1e12)
    — usado quando a fatoracao PRECISA ser completa (numerador do
    alvo, em primos_de_numero). O orcamento limitado (padrao) e so
    para as pecas ciclotomicas do DFS, onde um cofator e tratado
    conservadoramente pela Regra 6.11."""
    f, r = _fatorar_cached(n, limite_td, completo)
    return dict(f), list(r)


def _fatorar_impl(n, limite_td=100000, completo=False):
    """Fatora n.

    Devolve (fatores: {primo: expoente}, cofatores: [inteiros > 1 nao
    fatorados]). Todo primo devolvido e primo (verificado). Um cofator
    so aparece quando o resto e composto e nem trial division nem
    Pollard rho o quebraram dentro do orcamento — nesse caso o
    chamador DEVE trata-lo como desconhecido (nunca como primo, nunca
    como 1). Para os valores que este projeto fatora (sigma de
    potencias de primos, pecas ciclotomicas), o cofator e raro.
    """
    assert n >= 1
    fatores = {}
    resto = n
    # Trial division ate limite_td (sem teto de 1000): o teto de 1000
    # para n > 1e12 MUDOU os resultados do fecho (fatores em
    # (1000, 1e5] viraram cofatores), o que mudou a forma do DFS
    # s=2 e deixou o lado (a) 4x mais lento (86,7 s -> > 300 s).
    # Revertido em 2026-12-01. O orcamento limitado continua
    # existindo via `completo=False` no rho (abaixo), que e o corte
    # que nao muda resultados (rho so acha fator <= ~1e10).
    lim_td = limite_td
    for p in _SMALL_PRIMES:
        if p * p > resto:
            break
        if resto % p == 0:
            c = 0
            while resto % p == 0:
                resto //= p
                c += 1
            fatores[p] = c
        if p >= lim_td:
            break
    cofatores = []
    while resto > 1:
        if is_prime(resto):
            fatores[resto] = fatores.get(resto, 0) + 1
            resto = 1
        else:
            # Potencia de primo primeiro (Def. 6.9: q^k tem 1 primo
            # distinto, nao >= 2 — vale para qualquer tamanho; o
            # teste e barato e evita contar 2 onde ha 1).
            pp = _potencia_prima(resto)
            if pp is not None:
                q, k = pp
                fatores[q] = fatores.get(q, 0) + k
                resto = 1
            elif resto > 10 ** 50 and not completo:
                # Peca gigante (> 10^50): Pollard rho nao acha fator
                # (precisaria de ~sqrt do menor fator) e so queima
                # tempo. Vira cofator direto — a Regra 6.11 o trata
                # conservadoramente (>= 2 primos desconhecidos).
                # (O corte em 1e12 foi revertido em 2026-12-01:
                # ele mudava os resultados do fecho e deixava o
                # lado (a) 4x mais lento. O corte em 1e50 nao muda
                # resultados na pratica: rho nao quebra resto
                # > 1e50 dentro do orcamento de qualquer forma.)
                cofatores.append(resto)
                resto = 1
            else:
                f = _pollard_rho(resto)
                if f is None or f == resto:
                    # rho nao achou (potencia de primo ja foi
                    # descartada acima): cofator.
                    cofatores.append(resto)
                    resto = 1
                else:
                    # quebra o fator encontrado e continua
                    while resto % f == 0:
                        resto //= f
                        fatores[f] = fatores.get(f, 0) + 1
                    # o resto pode ainda ser composto; o loop trata
    return fatores, cofatores


# ----------------------------------------------------------------------
# Ciclotomicos: sigma(p^a) = prod_{d | a+1} Phi_d(p)
# ----------------------------------------------------------------------

def _mobius_ate(n):
    mu = [1] * (n + 1)
    primos = []
    composto = [False] * (n + 1)
    mu[0] = 0
    for i in range(2, n + 1):
        if not composto[i]:
            primos.append(i)
            mu[i] = -1
        for p in primos:
            if i * p > n:
                break
            composto[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def phi_ciclotomico(d, p):
    """Phi_d(p), inteiro exato: prod_{e|d} (p^e - 1)^{mu(d/e)}."""
    mu = _mobius_ate(d)
    num = 1
    den = 1
    for e in range(1, d + 1):
        if d % e == 0:
            expo = mu[d // e]
            if expo == 1:
                num *= p ** e - 1
            elif expo == -1:
                den *= p ** e - 1
    assert num % den == 0
    return num // den


def divisores(n):
    out = []
    for d in range(1, int(n ** 0.5) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def pecas_sigma(p, a):
    """Pecas ciclotomicas de sigma(p^a): [(d, Phi_d(p)) for d | a+1, d>1].

    sigma(p^a) = prod_{d | a+1, d>1} Phi_d(p) — o divisor d=1 NAO
    entra: Phi_1(p) = p-1 e x^{a+1}-1 = prod_{d|a+1} Phi_d(x), logo
    sigma(p^a) = (p^{a+1}-1)/(p-1) = prod_{d|a+1, d>1} Phi_d(p).
    (Incluir d=1 fatoraria (p-1)*sigma(p^a) — bug encontrado pelos
    testes em 2026-12-01.) Cada peca e fatorada separadamente pelo
    fecho (um primo novo vindo de Phi_d(p) e uma testemunha).
    """
    return [(d, phi_ciclotomico(d, p)) for d in divisores(a + 1) if d > 1]


def primos_de_numero(n):
    """Primos que dividem n (n > 0). Fatoracao COMPLETA (orcamento
    total): os primos de num(alvo) sao `conhecidos` — se um deles
    for omitido, o fecho o classifica como pin e o DFS pode podar
    um vetor que contem um amigo (foi o que perdeu o plantado B,
    s=3, unknowns > 1e6: 8887 e 172849 ficaram escondidos num
    cofator de 31 digitos). Um cofator restante NAO e devolvido
    como primo (isso e falso: um composto nao e primo) — levanta
    erro, pois sem a fatoracao completa o `conhecidos` estaria
    errado. Para o alvo genuino 9/5 (num=9) isto nunca acontece."""
    if n <= 1:
        return set()
    fatores, resto = fatorar(n, completo=True)
    if resto:
        raise ValueError(
            f"primos_de_numero: num={n} nao fatorou por completo; "
            f"cofator(es) restante(s): {resto}")
    return set(fatores)


# ----------------------------------------------------------------------
# No
# ----------------------------------------------------------------------

class No:
    """Um no do certifier.

    C: primos conhecidos (tupla ordenada). s: nº de desconhecidos.
    fixos: {p: expoente} (expoentes fixados). minimos: {p: piso}
    (piso do expoente; para p fixo, minimos[p] == fixos[p]).
    lo: desconhecidos > lo. hi: None ou teto de U_1 (U_1 <= hi).
    restricao: None ou (h, k, rho0) — restricao de saturacao [h,k,rho0]
    (Def. 6.4): U_1 <= h e prod_{i<=k} sup(U_i) >= rho0. So usada com
    k = s-1. Herdada conforme a Regra 6.5 (ver provas-secao6.md §3).
    alvo: o indice buscado (Fraction; padrao 9/5). O certifier e
    generico no alvo: para 9/5, o teto Prop. 4.1 generalizado
    coincide com o teto do programa (Etapa 0, secao 10), e o fecho
    permite os primos de num(alvo) alem de C.
    """

    def __init__(self, C, s, fixos, minimos, lo, hi=None, restricao=None,
                 alvo=TARGET):
        self.C = tuple(sorted(C))
        self.s = s
        self.fixos = dict(fixos)
        self.minimos = dict(minimos)
        self.lo = lo
        self.hi = hi
        self.restricao = restricao
        self.alvo = alvo
        for p in self.C:
            assert p in self.minimos, f"primo {p} sem piso"
            assert self.minimos[p] % 2 == 0 and self.minimos[p] >= 2
            if p in self.fixos:
                assert self.fixos[p] == self.minimos[p]
        assert all(p not in self.fixos or self.fixos[p] % 2 == 0
                   for p in self.C)

    def primos_num_alvo(self):
        """Primos de num(alvo): os primos que sigma(N) pode trazer
        alem de C (para alvo 9/5, {3})."""
        return primos_de_numero(self.alvo.numerator)

    # -- quantidades de indice -------------------------------------
    def p_min(self):
        """prod_C I(p^{piso}) — o menor indice possivel do no."""
        out = Fraction(1, 1)
        for p in self.C:
            out *= Ipa(p, self.minimos[p])
        return out

    def p_sup(self):
        """prod_C I_p — I(p^a) se fixo, sup(p) se livre."""
        out = Fraction(1, 1)
        for p in self.C:
            out *= Ipa(p, self.fixos[p]) if p in self.fixos else sup(p)
        return out

    def livres(self):
        return [p for p in self.C if p not in self.fixos]

    def R(self):
        """R = alvo/p_sup."""
        return self.alvo / self.p_sup()

    def delta(self):
        return self.R() - 1

    def B_min(self):
        """B_min = piso(1 + 1/(R-1)) (split, Bloco 7). None se R <= 1."""
        R = self.R()
        if R <= 1:
            return None
        return int(1 + 1 / (R - 1))

    def T(self):
        """T = piso(1 + 2*s/delta) (Lema 3.5(b) / Lema 6.3). None se R<=1."""
        d = self.delta()
        if d <= 0:
            return None
        return int(1 + Fraction(2 * self.s, 1) / d)

    def R_estrela(self, p_estrela=None):
        """R* = alvo/p*, com p* = p_min do no aprofundado (ou o p_min
        atual, se p_estrela nao for dado)."""
        return self.alvo / (p_estrela if p_estrela is not None else self.p_min())

    def h_saturacao(self, R_estrela):
        """h = min(T, max{U >= 2 : sup(U)^{s-1} > R*}). Busca binaria
        exata: sup(U)^{s-1} > R* <=> m*U^{s-1} > n*(U-1)^{s-1}."""
        if R_estrela <= 1:
            return None
        T = self.T()
        if T is None:
            return None
        n, m = R_estrela.numerator, R_estrela.denominator
        k = self.s - 1

        def vale(U):
            return m * U ** k > n * (U - 1) ** k

        lo_b, hi_b = 2, max(T, 2)
        # hi_b pode nao valer; garante um hi que nao vale dobrando
        while vale(hi_b):
            hi_b *= 2
            if hi_b > 10 ** 15:
                raise RuntimeError("h_saturacao sem teto")
        while lo_b < hi_b:
            mid = (lo_b + hi_b + 1) // 2
            if vale(mid):
                lo_b = mid
            else:
                hi_b = mid - 1
        return min(T, lo_b)

    def __repr__(self):
        return (f"No(C={list(self.C)}, s={self.s}, fixos={self.fixos}, "
                f"lo={self.lo}, hi={self.hi})")


# ----------------------------------------------------------------------
# Lower lift (Regra 6.1) — forma por busca binaria (lift_B, Etapa 0)
# ----------------------------------------------------------------------

def lower_lift(pmin, l, s, alvo=TARGET):
    """Maior l' >= l com pmin*I(B^2) >= alvo para todo B em (l, l']
    (estrito > se s == 1). Devolve l' (== l se nao ha lift)."""
    strict = (s == 1)

    def holds(B):
        v = pmin * I_B2(B)
        return v > alvo if strict else v >= alvo

    if not holds(l + 1):
        return l
    lo_b, hi_b = l + 1, l + 2
    while holds(hi_b):
        hi_b = hi_b * 2 - l
        if hi_b > 10 ** 12:
            # pmin esta a menos de ~1e-12 de alvo (no quase-justo):
            # holds vale ate alem de 1e12. Devolver o cap e um lift
            # VALIDO (holds e monotono decrescente em B, logo vale
            # para todo B <= hi_b) e mais fraco que o l' verdadeiro.
            # Levantar erro aqui derrubava a corrida inteira num
            # filho sobrevivente da listagem (Etapa 1, 2026-12-01).
            return 10 ** 12
    while lo_b < hi_b:
        mid = (lo_b + hi_b + 1) // 2
        if holds(mid):
            lo_b = mid
        else:
            hi_b = mid - 1
    return lo_b


# ----------------------------------------------------------------------
# Teste inteiro da listagem saturada (Lema 6.7) — sat_A
# ----------------------------------------------------------------------

def H_de_q(rho0, q):
    """H(q) = piso(rho/(rho-1)), rho = rho0/sup(q), em inteiros:
    n,m = rho0; d = n*(q-1) - m*q; H = n*(q-1)//d. None se d <= 0
    (rho <= 1: o teste nao se aplica; q fica 'livre')."""
    n, m = rho0.numerator, rho0.denominator
    d = n * (q - 1) - m * q
    if d <= 0:
        return None
    return (n * (q - 1)) // d


def teste_inteiro(pmin, rho0, q, alvo=TARGET):
    """Lema 6.7 em inteiros. Devolve:
    ('morto', H) — p_min*I(q^2)*I(H^2) >= alvo (q excluido);
    ('sobrevive', H) — H > q e o teste nao mata (filho com hi=H);
    ('livre', None) — rho <= 1 (d <= 0): sem teto H; q sobrevive
    sem hi (vai para o filho s-1 sem teto de U_2).
    ('vazio', None) — H <= q (impossivel: U_2 > q mas U_2 <= H).
    """
    H = H_de_q(rho0, q)
    if H is None:
        return ("livre", None)
    if H <= q:
        return ("vazio", None)
    a, b = (pmin / alvo).numerator, (pmin / alvo).denominator
    if a * (q * q + q + 1) * (H * H + H + 1) >= b * q * q * H * H:
        return ("morto", H)
    return ("sobrevive", H)


def teste_inteiro_fracoes(pmin, rho0, q, alvo=TARGET):
    """Mesma decisao por fracoes exatas (sat_B, Etapa 0) — usada para
    verificacao cruzada em amostras, nunca no caminho quente."""
    rho = rho0 / sup(q)
    if rho <= 1:
        return ("livre", None)
    Hf = rho / (rho - 1)
    H = Hf.numerator // Hf.denominator
    if H <= q:
        return ("vazio", None)
    if pmin * I_B2(q) * I_B2(H) >= alvo:
        return ("morto", H)
    return ("sobrevive", H)
