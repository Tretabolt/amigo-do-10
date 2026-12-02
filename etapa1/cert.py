#!/usr/bin/env python3
"""Etapa 1 — o certifier (implementacao propria, independente).

Fecha nos pela recursao, com as regras do artigo (Fifka,
arXiv:2611.28126, secoes 5-6) e as provas re-derivadas na Etapa 0:

  * kills: R1 (p_min >= 9/5), sup (p_sup*sup(lo+1)^s <= 9/5),
    Lema 5.5(i) (hi), hi <= lo / sem primo em (lo, hi];
  * fecho (R3) dos expoentes fixos: pins (<= lo mata; > lo reduz s),
    cofatores (Regra 6.11, so mata se coprimos);
  * lower lift (Regra 6.1);
  * s = 0: busca exata R2 (COM A CORRECAO DA ETAPA 0: a frase 2 do
    Lema 5.5(ii) e FALSA como escrita — NUNCA se mata um no por ela;
    com todos os expoentes fixos, descarta-se kappa e roda-se a
    busca exata);
  * s = 1: resolucao exata (DFS sobre os expoentes livres com poda
    pelo fecho + alvo por busca binaria);
  * s = 2: tetos L1/L2 (Lema 5.6) + tetos Prop. 4.1 + DFS com poda
    pelo fecho; fallback: enumeracao de U_1 com resolucao s=1
    (paralelizavel; recusa se o intervalo for largo demais);
  * s >= 3: split (Bloco 7 / Regra 5.4) em (a) hi=B-1, (b) U_1=B
    (se primo), (c) lo=B; lado (a) fecha por aprofundamento +
    Lema 5.5(i); lado (c) fecha pela maquinaria de banda:
    aprofundamento (secao 6.2, tau = 1/(nf*T^3)), passo de regiao
    (Regra 6.5, teto Prop. 4.1 com os L_i do Lema 6.3) e listagem
    saturada (Regra 6.6(ii), teste inteiro do Lema 6.7).

Toda conta que sustenta uma afirmacao matematica e exata
(int/Fraction). Uma RECUSA (excecao Recusa) nao e um kill: e o
certifier dizendo "nao sei fechar este no" — ela e registrada e
relatada, nunca silenciada. Zero recusas e necessario para um
certificado.
"""
import math
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import (TARGET, Ipa, I_B2, sup, is_prime, primos_no_intervalo,
                    lower_lift, teste_inteiro, teste_inteiro_fracoes, No)
from fecho import fecho_fixos, fecho_sigma
from prop41 import teto_expoente, teste_forte_D1

# Limites de seguranca (nao sao afirmacoes matematicas: se um deles
# for atingido, o certifier RECUSA, nao mata).
LIMITE_NOS = 2_000_000
LIMITE_ENUMERACAO_S2 = 20_000_000   # primos no fallback s=2
LIMITE_INTERVALO_DIRETO = 2000      # primos: abaixo disso, enumera U_1
LIMITE_EXPOENTE_S2 = 2000  # expoente a em _tentar_par/_tentar_um_fixo:
# acima disso, RECUSA (valvula de seguranca, 2026-12-02). O teto
# verdadeiro da Prop. 4.1 e ~dezenas (omega_r ~ 2-5 + lambda); um
# expoente alem de 2000 so ocorre na janela alvo >= sup(r), onde o
# laco nao tem break pelo alvo e rodaria ate o teto provado U (~Phi
# vezes o valor real). A valvula impede o travamento e reporta o no
# como recusado, nunca como certificado.


class Recusa(Exception):
    """O certifier nao sabe fechar este no. Nunca e um kill."""
    pass


class Estatisticas:
    def __init__(self):
        self.nos = 0
        self.mortos_R1 = 0
        self.mortos_sup = 0
        self.mortos_55i = 0
        self.mortos_hi = 0
        self.mortos_fecho = 0
        self.mortos_lift = 0
        self.pins = 0
        self.cofatores = 0
        self.splits = 0
        self.aprofundamentos = 0
        self.ramos_exatos_aprof = 0
        self.regioes = 0
        self.ramos_exatos_regiao = 0
        self.q_listados = 0
        self.q_mortos_teste = 0
        self.q_sobrevivem = 0
        self.q_livres = 0
        self.q_vazios = 0
        self.q_pre_skip = 0
        self.s1_resolvidos = 0
        self.s2_nos = 0
        self.s2_por_fecho = 0
        self.s2_por_enumeracao = 0
        self.s2_enumerados = 0
        self.amigos = []          # lista de N (int) encontrados
        self.recusas = []         # lista de (no, motivo)
        self.tempo_listagem = 0.0

    def resumo(self):
        return {
            "nos": self.nos, "mortos_R1": self.mortos_R1,
            "mortos_sup": self.mortos_sup, "mortos_55i": self.mortos_55i,
            "mortos_hi": self.mortos_hi, "mortos_fecho": self.mortos_fecho,
            "pins": self.pins, "cofatores": self.cofatores,
            "splits": self.splits,
            "aprofundamentos": self.aprofundamentos,
            "ramos_exatos_aprof": self.ramos_exatos_aprof,
            "regioes": self.regioes,
            "ramos_exatos_regiao": self.ramos_exatos_regiao,
            "q_listados": self.q_listados,
            "q_mortos_teste": self.q_mortos_teste,
            "q_sobrevivem": self.q_sobrevivem,
            "q_livres": self.q_livres, "q_vazios": self.q_vazios,
            "q_pre_skip": self.q_pre_skip,
            "s1_resolvidos": self.s1_resolvidos,
            "s2_nos": self.s2_nos, "s2_por_fecho": self.s2_por_fecho,
            "s2_por_enumeracao": self.s2_por_enumeracao,
            "s2_enumerados": self.s2_enumerados,
            "amigos": self.amigos, "recusas": len(self.recusas),
        }


def _hi_efetivo(no):
    """Menor teto de U_1: hi do no e/ou h da restricao de saturacao."""
    hs = []
    if no.hi is not None:
        hs.append(no.hi)
    if no.restricao is not None:
        hs.append(no.restricao[0])
    return min(hs) if hs else None


def _kill_hi(no, est):
    """Block 7 / Lema 5.5(i). Devolve True se o no morre.

    CORRECAO (Etapa 1, achado 1 da Etapa 0 — Lema 5.5(ii) falso
    como escrito): com s = 0 NAO se mata por hi/kappa. hi limita
    os desconhecidos; sem desconhecidos ele e vacuo, e o no deve
    ir para a busca exata R2 (passo 2 de _certifica_interno), que
    decide por conta propria. Antes desta correcao, _kill_hi
    matava todo no s=0 com hi definido e perdia amigos (ex.:
    N = 5^2*7^2*11^2 com hi=7 morria em mortos_hi; sem hi, R2 o
    encontra). Ver teste 7 em testes/test_cert.py.
    """
    if no.s == 0:
        return False
    hi = _hi_efetivo(no)
    if hi is None:
        return False
    if hi <= no.lo:
        est.mortos_hi += 1
        return True
    # existe algum primo em (lo, hi] fora de C?
    q = no.lo
    while True:
        q += 1
        if q > hi:
            est.mortos_hi += 1
            return True
        if is_prime(q) and q not in no.C:
            break
        if q - no.lo > 10 ** 7:
            # intervalo absurdo sem primo fora de C: nao deve acontecer
            # (ha primos a cada ~log); recusa em vez de assumir.
            raise Recusa(f"sem primo em (lo,hi] apos 1e7: {no}")
    # Lema 5.5(i): p_min * I(hi^2) > 9/5 mata; com s >= 2, == tambem
    # mata (o produto dos desconhecidos e > I(hi^2)... ver prova).
    v = no.p_min() * I_B2(hi)
    if v > no.alvo or (no.s >= 2 and v == no.alvo):
        est.mortos_55i += 1
        return True
    return False


def _kill_indice(no, est):
    """R1 e sup-kill. Devolve True se o no morre."""
    if no.s >= 1 and no.p_min() >= no.alvo:
        est.mortos_R1 += 1
        return True
    if no.s >= 1:
        # total < p_sup * sup(lo+1)^s (cada I(U^a) < sup(U) <= sup(lo+1))
        if no.p_sup() * sup(no.lo + 1) ** no.s <= no.alvo:
            est.mortos_sup += 1
            return True
    return False


# ----------------------------------------------------------------------
# s = 0: busca exata R2 (com a correcao do Lema 5.5(ii))
# ----------------------------------------------------------------------

def _busca_R2(no, est):
    """Todos os expoentes fixos ou com teto Prop. 4.1 (L vazio).
    Ramifica os livres em [piso, A_p]; poda pelo produto parcial;
    amigo se prod I(p^a) == 9/5 exatamente. kappa/hi sao IGNORADOS
    aqui (correcao da Etapa 0: a frase 2 do Lema 5.5(ii) e falsa;
    com tudo fixo, roda-se a busca exata)."""
    livres = no.livres()
    tetos = {}
    for p in livres:
        tetos[p] = teto_expoente(no, p, [])
    # produto minimo/maximo dos restantes (para poda)
    mins = {}
    maxs = {}
    for p in livres:
        mins[p] = Ipa(p, no.minimos[p])
        maxs[p] = sup(p)
    # ordem: maiores tetos primeiro (poda mais cedo)
    ordem = sorted(livres, key=lambda p: tetos[p] - no.minimos[p],
                   reverse=True)
    sufixo_min = [Fraction(1, 1)] * (len(ordem) + 1)
    sufixo_max = [Fraction(1, 1)] * (len(ordem) + 1)
    for i in range(len(ordem) - 1, -1, -1):
        sufixo_min[i] = sufixo_min[i + 1] * mins[ordem[i]]
        sufixo_max[i] = sufixo_max[i + 1] * maxs[ordem[i]]

    def dfs(i, prod, atrib):
        if i == len(ordem):
            if prod == no.alvo:
                N = 1
                for p, a in atrib.items():
                    N *= p ** a
                for p, a in no.fixos.items():
                    N *= p ** a
                est.amigos.append(N)
            return
        p = ordem[i]
        for a in range(no.minimos[p], tetos[p] + 1, 2):
            novo = prod * Ipa(p, a)
            if novo * sufixo_max[i + 1] < no.alvo:
                continue
            if novo * sufixo_min[i + 1] > no.alvo:
                # Ipa cresce com a: valores maiores de a so pioram
                break
            atrib[p] = a
            dfs(i + 1, novo, atrib)
            del atrib[p]

    base = Fraction(1, 1)
    for p, a in no.fixos.items():
        base *= Ipa(p, a)
    dfs(0, base, {})
    return


# ----------------------------------------------------------------------
# s = 1: resolucao exata
# ----------------------------------------------------------------------

def _resolver_s1(no, est):
    """Um desconhecido U. DFS sobre os expoentes livres com poda pelo
    fecho (fatores fora de C u {3} tem de ser um unico primo U*), e
    alvo exato por busca binaria. Amigo se I(U^a) == TARGET/I_C."""
    est.s1_resolvidos += 1
    if no.delta() <= 0:
        # p_sup >= 9/5: o L1 do Lema 5.6 e indefinido. FALLBACK
        # (Etapa 1): se hi estiver definido, usa L1 = hi — os
        # desconhecidos sao <= hi por construcao do no, e o teto da
        # Prop. 4.1 com L = [hi] continua valido (omega_r cresce
        # com L, logo o teto so fica mais frouxo). Sem hi, recusa.
        hi0 = _hi_efetivo(no)
        if hi0 is None:
            raise Recusa(f"s=1 com delta<=0 e sem hi (p_sup>=9/5): {no}")
        L1 = hi0
    else:
        L1 = int(1 + Fraction(2, 1) / no.delta())
    hi = _hi_efetivo(no)
    topo = min([L1] + ([hi] if hi is not None else []))
    livres = no.livres()
    tetos = {p: teto_expoente(no, p, [L1]) for p in livres}
    base = Fraction(1, 1)
    for p, a in no.fixos.items():
        base *= Ipa(p, a)
    conhecidos = set(no.C) | set(no.primos_num_alvo())
    cache_fecha = {}

    def fecho_de(p, a):
        if (p, a) not in cache_fecha:
            cache_fecha[(p, a)] = fecho_sigma(p, a, conhecidos)
        return cache_fecha[(p, a)]

    # DFS: atribui expoentes; `forcado` = primo U* ja revelado pelo
    # fecho (ou None). Fatores fora de C u {3} tem de ser todos o
    # mesmo primo.
    def dfs(i, prod, atrib, forcado):
        if i == len(livres):
            alvo = no.alvo / prod
            if forcado is not None:
                U = forcado
                if U <= no.lo or U in no.C or (hi is not None and U > hi):
                    return
                if not is_prime(U):
                    return
                A_U = teto_expoente(no, U, [L1]) if U not in no.C else None
                # teto para o primo U (desconhecido): usa a mesma
                # formula com r=U (U e conhecido aqui, pois foi forcado)
                for a in range(2, A_U + 1, 2):
                    if Ipa(U, a) == alvo:
                        N = 1
                        for p, aa in atrib.items():
                            N *= p ** aa
                        for p, aa in no.fixos.items():
                            N *= p ** aa
                        N *= U ** a
                        est.amigos.append(N)
                        return
                return
            # nenhum fator externo: resolve U pelo alvo, por busca
            # binaria em a crescente (U(a) crescente em a).
            # Termino (prova): um amigo (U,a) precisa de I(U^a)=alvo
            # e I(U^a) < sup(U), logo sup(U) > alvo, i.e.
            # U <= alvo/(alvo-1). Como U(a) (o menor U com
            # I(U^a) <= alvo) e nao-decrescente em a, quando
            # U(a) > alvo/(alvo-1) nenhum a' >= a pode dar amigo.
            U_max_amigo = alvo // (alvo - 1)
            a = 2
            while True:
                # menor U com I(U^a) <= alvo (I decresce em U)
                lo_b, hi_b = no.lo + 1, topo
                if Ipa(hi_b, a) > alvo:
                    # nem no topo o indice desce o bastante: a maior
                    # so piora (U(a) crescente) -> para
                    return
                while lo_b < hi_b:
                    mid = (lo_b + hi_b) // 2
                    if Ipa(mid, a) <= alvo:
                        hi_b = mid
                    else:
                        lo_b = mid + 1
                U = lo_b
                if U > U_max_amigo:
                    # sup(U) <= alvo para todo U >= U(a): nenhum
                    # (U,a') com a' >= a pode ter I(U^a') == alvo
                    return
                if Ipa(U, a) == alvo and is_prime(U) and U not in no.C:
                    A_U = teto_expoente(no, U, [L1])
                    if a <= A_U:
                        N = 1
                        for p, aa in atrib.items():
                            N *= p ** aa
                        for p, aa in no.fixos.items():
                            N *= p ** aa
                        N *= U ** a
                        est.amigos.append(N)
                a += 2
            return
        p = livres[i]
        for a in range(no.minimos[p], tetos[p] + 1, 2):
            pins, cof, _ = fecho_de(p, a)
            novo_forcado = forcado
            ok = True
            for q in pins:
                if novo_forcado is None:
                    novo_forcado = q
                elif novo_forcado != q:
                    ok = False
                    break
            if not ok:
                continue
            if novo_forcado is not None and (
                    novo_forcado <= no.lo or novo_forcado in no.C
                    or (hi is not None and novo_forcado > hi)):
                continue
            if cof:
                # cofator nao fatorado: nao revela U*, mas tambem nao
                # mata (informacao a menos). Segue sem forcar.
                pass
            atrib[p] = a
            dfs(i + 1, prod * Ipa(p, a), atrib, novo_forcado)
            del atrib[p]

    dfs(0, base, {}, None)


# ----------------------------------------------------------------------
# s = 2
# ----------------------------------------------------------------------

def _tetos_s2(no):
    """L1, L2 (Lema 5.6) e m' para um no com s=2. Devolve
    (L1, L2, m, R).

    FALLBACK (Etapa 1): se R <= 1 (p_sup >= 9/5) e hi estiver
    definido, devolve L1 = L2 = hi + 1 (os desconhecidos sao <= hi;
    o +1 e porque _tentar_par testa U < L). O teto da Prop. 4.1
    com L = [hi+1, hi+1] continua valido (omega_r cresce com L).
    Sem hi, recusa (o regime R <= 1 sem teto superior nao tem
    fechamento implementado).
    """
    R = no.R()
    if R <= 1:
        hi = _hi_efetivo(no)
        if hi is None:
            raise Recusa(f"s=2 com R<=1 e sem hi (p_sup>=9/5): {no}")
        return hi + 1, hi + 1, R.denominator, R
    delta = R - 1
    L1 = int(1 + Fraction(4, 1) / delta)
    m = R.denominator  # R = n/m em termos minimos; m e o denominador
    L2 = int(1 + m * L1)
    return L1, L2, m, R


def _resolver_s1_dado(no_s1, est, L1):
    """Resolve um no s=1 ja com o primo listado (reusa _resolver_s1
    com o L1 do pai — o teto de U no filho usa o delta do filho;
    _resolver_s1 recalcula tudo a partir do no)."""
    _resolver_s1(no_s1, est)


def _trata_s2(no, est):
    """No com s=2. Primeiro o DFS com poda pelo fecho (os fatores
    externos revelam U_1/U_2); o que nao se resolve assim cai no
    fallback de enumeracao (com teto Prop. 4.1 por primo)."""
    est.s2_nos += 1
    L1, L2, m, R = _tetos_s2(no)
    hi = _hi_efetivo(no)
    livres = no.livres()
    # Tetos sob demanda (2026-12-02): o teto exato de omega_r para um
    # primo grande (52361, ~1.5 s por chamada) so e calculado se o DFS
    # realmente alcancar esse primo. Antes, os tetos de TODOS os primos
    # livres eram calculados antes do DFS — e o DFS poda quase tudo no
    # primeiro primo (sigma(7^a) quase sempre revela um primo <= lo),
    # de modo que o teto de 52361 era pago em todos os nos s=2 sem
    # nunca ser usado. O valor e o mesmo; so muda QUANDO e calculado.
    # (Sem isso, o conserto exato de omega_r deixaria o lado (b) ~19x
    # mais lento: ~2.1 s por filho s=2 em vez de 0.11 s.)
    tetos = {}

    def teto_de(p):
        if p not in tetos:
            tetos[p] = teto_expoente(no, p, [L1, L2])
        return tetos[p]

    base = Fraction(1, 1)
    for p, a in no.fixos.items():
        base *= Ipa(p, a)
    conhecidos = set(no.C) | set(no.primos_num_alvo())
    cache_fecha = {}

    def fecho_de(p, a):
        if (p, a) not in cache_fecha:
            cache_fecha[(p, a)] = fecho_sigma(p, a, conhecidos)
        return cache_fecha[(p, a)]

    # Limite superior de U_1: sup(U_1)^2 > R (Lema 3.5(a) com
    # sup(U_2) < sup(U_1)) e U_1 < L1 e U_1 <= hi.
    def teto_U1():
        # maior U com (U/(U-1))^2 > R
        n, mm = R.numerator, R.denominator
        lo_b, hi_b = 2, max(L1, 2)
        while mm * hi_b * hi_b <= n * (hi_b - 1) * (hi_b - 1):
            hi_b //= 2
            if hi_b < 3:
                return 2
        while lo_b < hi_b:
            mid = (lo_b + hi_b + 1) // 2
            if mm * mid * mid > n * (mid - 1) * (mid - 1):
                lo_b = mid
            else:
                hi_b = mid - 1
        cands = [lo_b, L1]
        if hi is not None:
            cands.append(hi)
        return min(cands)

    U1_max = teto_U1()
    resolvidos_fecho = [0]

    def dfs(i, prod, atrib, externos, cofs):
        """externos: set de primos fora de C u {3} revelados (<= 2).
        cofs: lista de cofatores nao fatorados no caminho (cada um
        tem >= 2 primos distintos, Def. 6.9). Poda pela Regra 6.11
        (corrigida, Etapa 0): se os cofatores forem dois a dois
        coprimos e coprimos com os pins, entao #externos + 2*#cofs
        e o numero exato de primos desconhecidos no caminho; se
        exceder s=2, o vetor nao pode conter um amigo. Sem a
        coprimalidade (gcd > 1), nao se poda por cofatores — dois
        cofatores podem compartilhar um primo.
        """
        if i == len(livres):
            _fechar_s2_vetor(no, est, prod, atrib, externos, L1, L2,
                             U1_max, hi, resolvidos_fecho)
            return
        p = livres[i]
        for a in range(no.minimos[p], teto_de(p) + 1, 2):
            pins, cof, _ = fecho_de(p, a)
            novos = set(externos) | set(pins)
            if len(novos) > 2:
                continue
            if any(q <= no.lo or q in no.C for q in novos):
                continue
            novos_cofs = list(cofs) + list(cof)
            if novos_cofs:
                import math
                coprimos = True
                for x in range(len(novos_cofs)):
                    for y in range(x + 1, len(novos_cofs)):
                        if math.gcd(novos_cofs[x], novos_cofs[y]) > 1:
                            coprimos = False
                            break
                    if not coprimos:
                        break
                    for q in novos:
                        if novos_cofs[x] % q == 0:
                            coprimos = False
                            break
                    if not coprimos:
                        break
                if coprimos and len(novos) + 2 * len(novos_cofs) > 2:
                    continue
            atrib[p] = a
            dfs(i + 1, prod * Ipa(p, a), atrib, novos, novos_cofs)
            del atrib[p]

    dfs(0, base, {}, set(), [])
    if resolvidos_fecho[0] == 0:
        # Nenhum vetor revelou os desconhecidos: o DFS nao bastou.
        # (O fallback de enumeracao roda dentro de _fechar_s2_vetor
        # quando externos == vazio; este contador so marca o caso.)
        pass


def _fechar_s2_vetor(no, est, prod, atrib, externos, L1, L2, U1_max,
                     hi, resolvidos):
    """Fecha um vetor de expoentes de C num no s=2: resolve (U_1, U_2)
    com I(U_1^a1)*I(U_2^a2) = TARGET/prod."""
    alvo = no.alvo / prod
    if len(externos) == 2:
        U1c, U2c = sorted(externos)
        _tentar_par(no, est, prod, atrib, U1c, U2c, L1, L2, resolvidos)
        return
    if len(externos) == 1:
        (q,) = tuple(externos)
        # q e U_1 ou U_2. Tenta os dois papeis; o outro sai pelo alvo.
        _tentar_um_fixo(no, est, prod, atrib, q, L1, L2, U1_max, hi,
                         resolvidos)
        return
    # 0 externos: fallback — enumera U_1 primo em (lo, U1_max] e
    # resolve U_2 pelo alvo (s=1). Caro; com orcamento e paralelo
    # quando o intervalo e grande (ver rodar_residual.py).
    est.s2_por_enumeracao += 1
    primos = primos_no_intervalo(no.lo, U1_max)
    est.s2_enumerados += len(primos)
    if len(primos) > LIMITE_ENUMERACAO_S2:
        raise Recusa(f"s=2: enumeracao de U_1 com {len(primos)} primos "
                     f"em {no} (limite {LIMITE_ENUMERACAO_S2})")
    for U1 in primos:
        if U1 in no.C:
            continue
        filho = No(sorted(set(no.C) | {U1}), 1,
                   dict(no.fixos), {**no.minimos, U1: 2},
                   U1, hi, None, alvo=no.alvo)
        # o filho herda os expoentes atribuidos de C
        filho.fixos.update(atrib)
        filho.minimos.update(atrib)
        _resolver_s1(filho, est)


def _tentar_par(no, est, prod, atrib, U1, U2, L1, L2, resolvidos):
    """(U_1, U_2) ambos revelados pelo fecho: testa os pares (a1, a2)
    com tetos Prop. 4.1 (r=U_1, r=U_2, L=[L1, L2]).

    Guardas de alvo (2026-12-02, com o teto provado de omega_r): sem
    elas, um A enorme (o teto provado U e ~Phi vezes o valor real,
    para r grande) faria a enumeracao explodir — o laco interno nao
    tinha break e rodava ate A2. I(U1^a1)*I(U2^a2) < sup(U1)*sup(U2),
    logo alvo >= sup(U1)*sup(U2) nao tem solucao; e I cresce com a,
    logo o produto so cresce em a2 e o break e exato. A valvula
    LIMITE_EXPOENTE_S2 recusa (nao certifica) se um expoente passar
    dela."""
    if U1 <= no.lo or U2 <= U1 or U1 in no.C or U2 in no.C:
        return
    if not (is_prime(U1) and is_prime(U2)):
        return
    hi = _hi_efetivo(no)
    if hi is not None and U1 > hi:
        return
    if U1 >= L1 or U2 >= L2:
        return
    alvo = no.alvo / prod
    if alvo >= sup(U1) * sup(U2):
        return
    A1 = teto_expoente(no, U1, [L1, L2])
    A2 = teto_expoente(no, U2, [L1, L2])
    for a1 in range(2, A1 + 1, 2):
        if a1 > LIMITE_EXPOENTE_S2:
            raise Recusa(f"_tentar_par: a1>{LIMITE_EXPOENTE_S2} no {no}")
        v1 = Ipa(U1, a1)
        if v1 >= alvo:
            break
        for a2 in range(2, A2 + 1, 2):
            if a2 > LIMITE_EXPOENTE_S2:
                raise Recusa(f"_tentar_par: a2>{LIMITE_EXPOENTE_S2} no {no}")
            v2 = Ipa(U2, a2)
            if v1 * v2 > alvo:
                break
            if v1 * v2 == alvo:
                N = 1
                for p, aa in atrib.items():
                    N *= p ** aa
                for p, aa in no.fixos.items():
                    N *= p ** aa
                N *= U1 ** a1 * U2 ** a2
                est.amigos.append(N)
                resolvidos[0] += 1
                return


def _tentar_um_fixo(no, est, prod, atrib, q, L1, L2, U1_max, hi,
                    resolvidos):
    """Um primo externo q revelado: q e U_1 ou U_2. Para cada papel,
    resolve o outro pelo alvo (busca binaria exata).

    Guardas de alvo (2026-12-02, com o teto provado de omega_r):
    I(q^a1)*I(U2^a2) < sup(q)^2 (U2 > q), logo alvo >= sup(q)^2 nao
    tem solucao no papel 1; no papel 2, alvo >= sup(U1)*sup(q) nao
    tem solucao para esse U1. Sem elas, um A enorme (teto provado U
    para r grande) faria os lacos rodarem ate A — o laco de a1 do
    papel 1 so quebra quando resto <= 1, o que nunca acontece na
    janela sup(q) <= alvo < sup(q)^2. A valvula LIMITE_EXPOENTE_S2
    recusa (nao certifica) se um expoente passar dela."""
    alvo = no.alvo / prod
    # papel 1: q = U_1; resolve U_2
    if q > no.lo and q not in no.C and is_prime(q) and q < L1 and (
            hi is None or q <= hi):
        if alvo >= sup(q) ** 2:
            pass  # sem solucao no papel 1
        else:
            A1 = teto_expoente(no, q, [L1, L2])
            for a1 in range(2, A1 + 1, 2):
                if a1 > LIMITE_EXPOENTE_S2:
                    raise Recusa(f"_tentar_um_fixo p1: a1>{LIMITE_EXPOENTE_S2} no {no}")
                resto = alvo / Ipa(q, a1)
                if resto <= 1:
                    break
                U2 = _resolver_U_por_alvo(resto, q, L2, hi)
                if U2 is not None:
                    A2 = teto_expoente(no, U2, [L1, L2])
                    for a2 in range(2, A2 + 1, 2):
                        if a2 > LIMITE_EXPOENTE_S2:
                            raise Recusa(f"_tentar_um_fixo p1: a2>{LIMITE_EXPOENTE_S2} no {no}")
                        v2 = Ipa(U2, a2)
                        if v2 > resto:
                            break
                        if v2 == resto:
                            N = 1
                            for p, aa in atrib.items():
                                N *= p ** aa
                            for p, aa in no.fixos.items():
                                N *= p ** aa
                            N *= q ** a1 * U2 ** a2
                            est.amigos.append(N)
                            resolvidos[0] += 1
                            return
    # papel 2: q = U_2; resolve U_1 < q pelo alvo (enumeracao curta:
    # U_1 < q e U_1 > lo; usa o mesmo caminho do fallback, mas com
    # topo = q).
    if q > no.lo and q not in no.C and is_prime(q):
        for U1 in primos_no_intervalo(no.lo, min(q - 1, U1_max)):
            if U1 in no.C:
                continue
            if alvo >= sup(U1) * sup(q):
                continue  # sem solucao para esse U1
            A1 = teto_expoente(no, U1, [L1, L2])
            for a1 in range(2, A1 + 1, 2):
                if a1 > LIMITE_EXPOENTE_S2:
                    raise Recusa(f"_tentar_um_fixo p2: a1>{LIMITE_EXPOENTE_S2} no {no}")
                resto = alvo / Ipa(U1, a1)
                if resto <= 1:
                    break
                if Ipa(q, 2) > resto:
                    # U_2 = q com a2 >= 2 ja passa do alvo
                    continue
                A2 = teto_expoente(no, q, [L1, L2])
                for a2 in range(2, A2 + 1, 2):
                    if a2 > LIMITE_EXPOENTE_S2:
                        raise Recusa(f"_tentar_um_fixo p2: a2>{LIMITE_EXPOENTE_S2} no {no}")
                    v2 = Ipa(q, a2)
                    if v2 > resto:
                        break
                    if v2 == resto:
                        N = 1
                        for p, aa in atrib.items():
                            N *= p ** aa
                        for p, aa in no.fixos.items():
                            N *= p ** aa
                        N *= U1 ** a1 * q ** a2
                        est.amigos.append(N)
                        resolvidos[0] += 1
                        return


def _resolver_U_por_alvo(alvo, lo_U, topo, hi):
    """Menor U > lo_U com I(U^2) <= alvo (I decresce em U), por busca
    binaria exata; devolve U se I(U^a) == alvo para algum a par, senao
    None. (Usado quando o outro primo ja esta fixo: U e determinado
    pelo alvo a menos de 1 inteiro, qualquer que seja a.)"""
    if hi is not None:
        topo = min(topo, hi)
    if topo <= lo_U:
        return None
    # I(U^2) decresce em U; acha o menor U com I(U^2) <= alvo
    if Ipa(topo, 2) > alvo:
        return None
    lo_b, hi_b = lo_U + 1, topo
    while lo_b < hi_b:
        mid = (lo_b + hi_b) // 2
        if Ipa(mid, 2) <= alvo:
            hi_b = mid
        else:
            lo_b = mid + 1
    for U in (lo_b - 1, lo_b, lo_b + 1):
        if U <= lo_U or U > topo or not is_prime(U):
            continue
        a = 2
        while a <= 10000:
            v = Ipa(U, a)
            if v == alvo:
                return U
            if v > alvo:
                break  # I(U^a) cresce com a: passou do alvo, nenhum a maior serve.
            a += 2
        # I(U^a) cresce com a; se I(U^2) > alvo, nenhum a serve.
        if Ipa(U, 2) > alvo:
            continue
    return None


# ----------------------------------------------------------------------
# Aprofundamento (secao 6.2) e passo de regiao (Regra 6.5)
# ----------------------------------------------------------------------

def _razao(no, p):
    """I_p / I(p^{piso}) - 1 (p livre)."""
    return sup(p) / Ipa(p, no.minimos[p]) - 1


def _expoente_aprofundado(no, p, tau):
    """Menor a par >= piso com I_p/I(p^a) - 1 <= tau (deep_B)."""
    m = no.minimos[p]
    a0 = m if m % 2 == 0 else m + 1
    Ip = sup(p)
    need = Ip / (1 + tau)
    if Ipa(p, a0) >= need:
        return a0
    k_hi = 1
    while Ipa(p, a0 + 2 * k_hi) < need:
        k_hi *= 2
        if k_hi > 10000:
            raise Recusa(f"aprofundamento sem teto p={p} no {no}")
    k_lo = 0
    while k_hi - k_lo > 1:
        k_mid = (k_lo + k_hi) // 2
        if Ipa(p, a0 + 2 * k_mid) >= need:
            k_hi = k_mid
        else:
            k_lo = k_mid
    return a0 + 2 * k_hi


def aprofundar(no, est, ao_deep):
    """Ramifica (R7) o primo livre de maior razao ate todos <= tau =
    1/(nf*T^3). Filhos exatos vao para certifica(); a folha
    aprofundada vai para ao_deep()."""
    est.aprofundamentos += 1
    livres = no.livres()
    if not livres:
        ao_deep(no)
        return
    T = no.T()
    if T is None:
        raise Recusa(f"aprofundamento com T indefinido (R<=1): {no}")
    tau = Fraction(1, len(livres) * T ** 3)
    # maior razao
    p_max = max(livres, key=lambda p: _razao(no, p))
    if _razao(no, p_max) <= tau:
        ao_deep(no)
        return
    A = _expoente_aprofundado(no, p_max, tau)
    m = no.minimos[p_max]
    for a in range(m, A, 2):
        est.ramos_exatos_aprof += 1
        filho = No(no.C, no.s, {**no.fixos, p_max: a},
                   {**no.minimos, p_max: a}, no.lo, no.hi, no.restricao, alvo=no.alvo)
        certifica(filho, est)
    filho_cauda = No(no.C, no.s, dict(no.fixos),
                     {**no.minimos, p_max: A}, no.lo, no.hi, no.restricao, alvo=no.alvo)
    aprofundar(filho_cauda, est, ao_deep)


def _tetos_lema63(no, R_estrela):
    """L_i do Lema 6.3: L_1 = T, L_{t+1} = 1 + 2(s-t)*m*prod_{i<=t} L_i,
    com m* = denominador de R*."""
    T = no.T()
    if T is None:
        raise Recusa(f"Lema 6.3 com T indefinido: {no}")
    m_star = R_estrela.denominator
    L = [T]
    prod = T
    for t in range(1, no.s):
        L_t1 = 1 + 2 * (no.s - t) * m_star * prod
        L.append(L_t1)
        prod *= L_t1
    return L


def _banda_sem_55i(no):
    """True se 5.5(i) NUNCA pode disparar neste no e ele e de banda.

    5.5(i) mata quando p_min*I(hi^2) > 9/5 (ou == com s>=2). Como
    p_min <= p_sup sempre — com desigualdade ESTRITA havendo primos
    livres (I(p^a) < sup(p)) —, se p_sup*I(hi^2) <= alvo entao
    v = p_min*I(hi^2) < alvo sempre, e nenhum aprofundamento pode
    fazer 5.5(i) disparar. E o caso do filho_c da familia (Etapa 1):
    hi herdado do residual (102507527) e maior que o B proprio, e o
    deficit e 1.3e-9 (52363) a 4.7e-8 (52433). A rota correta ali e a
    maquinaria de banda (passo de regiao + listagem), nao a recusa.
    """
    hi = _hi_efetivo(no)
    if hi is None:
        return False
    B = no.B_min()
    if B is None:
        return False
    if no.lo < B - 1:
        return False
    if not no.livres():
        return False
    return no.p_sup() * I_B2(hi) <= no.alvo


def passo_regiao(no, est):
    """Regra 6.5. no ja aprofundado (s >= 3, p_sup < 9/5, R* > 1).
    Escolhe r (maior razao), A = teto Prop. 4.1 com os L_i do Lema
    6.3, h = min(T, max{U: sup(U)^{s-1} > R*}). Filhos exatos
    (a_r em [m(r), A]) vao para certifica(); a cauda (m(r) elevado
    acima de A, com [h, s-1, R*]) vai para a listagem saturada.

    LIMITACAO CONHECIDA (2026-12-01): sem primo livre, recusa.
    Um no s>=3 sem primos livres so e alcancado quando o fecho nao
    pinou nenhum expoente fixo — o que, para alvo 9/5, nao acontece
    no no residual: todo expoente fixado (7^32, 11^26, 13^24, 97^14)
    produz um pin <= lo e mata o filho, e 31^18 / 52361^6 pinam e
    baixam s para <= 2. A recusa e, portanto, inalcancavel no no
    residual (a corrida o confirmara com 0 recusas); para alvos
    sinteticos (amigos plantados) ela pode aparecer e precisa de um
    fallback (listagem saturada) — ver relatorio da Etapa 1.
    """
    est.regioes += 1
    if no.s < 3:
        raise Recusa(f"passo de regiao com s<3: {no}")
    if no.p_sup() >= no.alvo:
        raise Recusa(f"passo de regiao com p_sup>=9/5: {no}")
    R_estrela = no.R_estrela()
    if R_estrela <= 1:
        raise Recusa(f"passo de regiao com R*<=1: {no}")
    L = _tetos_lema63(no, R_estrela)
    livres = no.livres()
    if not livres:
        raise Recusa(f"passo de regiao sem primo livre: {no}")
    r = max(livres, key=lambda p: _razao(no, p))
    if r > 10 ** 6:
        raise Recusa(f"passo de regiao com r={r} > 1e6: {no}")
    A = teto_expoente(no, r, L)
    h = no.h_saturacao(R_estrela)
    if h is None:
        raise Recusa(f"passo de regiao com h indefinido: {no}")
    m_r = no.minimos[r]
    for a in range(m_r, A + 1, 2):
        est.ramos_exatos_regiao += 1
        filho = No(no.C, no.s, {**no.fixos, r: a},
                   {**no.minimos, r: a}, no.lo, no.hi, no.restricao, alvo=no.alvo)
        certifica(filho, est)
    novo_piso = A + 1 if A % 2 == 1 else A + 2
    cauda = No(no.C, no.s, dict(no.fixos),
               {**no.minimos, r: novo_piso}, no.lo, no.hi,
               (h, no.s - 1, R_estrela), alvo=no.alvo)
    listagem_saturada(cauda, est)


def listagem_saturada(no, est):
    """Regra 6.6(ii). no e a cauda do passo de regiao, com restricao
    [h, s-1, R*]. Lista q primo em (lo, h]; pre-skip p_min*I(q^2) >=
    9/5; teste inteiro do Lema 6.7; sobreviventes viram filhos s-1
    com hi = H(q) (ou sem hi, se 'livre')."""
    import time
    t0 = time.time()
    h, k, rho0 = no.restricao
    assert k == no.s - 1
    pmin = no.p_min()
    # A listagem cobre U_1 em (lo, h] pela restricao de saturacao —
    # e, se o no tem hi (U_1 <= hi, herdado), em (lo, min(h, hi)].
    # Sem o cap, um no de banda com hi setado listaria primos alem
    # do hi do pai (trabalho a mais; os filhos com q > hi nao
    # pertencem ao no). Fix da recusa da familia, 2026-12-01.
    h_list = min(h, no.hi) if no.hi is not None else h
    # pre-skip: pmin*I(q^2) >= 9/5 <=> q <= q0 (I(q^2) decresce em q)
    # acha q0 por busca binaria exata
    lo_b, hi_b = no.lo, h_list
    # invariante: q0 e o maior q com pmin*I(q^2) >= TARGET
    if pmin * I_B2(no.lo + 1) < no.alvo:
        q0 = no.lo
    else:
        while lo_b < hi_b:
            mid = (lo_b + hi_b + 1) // 2
            if pmin * I_B2(mid) >= no.alvo:
                lo_b = mid
            else:
                hi_b = mid - 1
        q0 = lo_b
    primos = primos_no_intervalo(no.lo, h_list)
    est.q_listados += len(primos)
    # verificacao cruzada por fracoes numa amostra deterministica
    amostra = set(primos[::997]) | set(primos[:5]) | set(primos[-5:])
    for q in primos:
        if q in no.C:
            continue
        if q <= q0:
            est.q_pre_skip += 1
            continue
        res, H = teste_inteiro(pmin, rho0, q, no.alvo)
        if q in amostra:
            res2, H2 = teste_inteiro_fracoes(pmin, rho0, q, no.alvo)
            if (res, H) != (res2, H2):
                raise Recusa(f"teste inteiro diverge do de fracoes: "
                             f"q={q} int={(res, H)} frac={(res2, H2)}")
        if res == "morto":
            est.q_mortos_teste += 1
        elif res == "vazio":
            est.q_vazios += 1
        elif res == "livre":
            est.q_livres += 1
            filho = No(sorted(set(no.C) | {q}), no.s - 1,
                       dict(no.fixos), {**no.minimos, q: 2},
                       q, no.hi, None, alvo=no.alvo)
            certifica(filho, est)
        else:  # sobrevive
            est.q_sobrevivem += 1
            filho = No(sorted(set(no.C) | {q}), no.s - 1,
                       dict(no.fixos), {**no.minimos, q: 2},
                       q, H, None, alvo=no.alvo)
            certifica(filho, est)
    est.tempo_listagem += time.time() - t0


# ----------------------------------------------------------------------
# Entrada principal
# ----------------------------------------------------------------------

def certifica(no, est):
    """Fecha o no (recursivo). Amigos vao para est.amigos; recusas
    para est.recusas (via excecao Recusa capturada aqui)."""
    if est.nos >= LIMITE_NOS:
        est.recusas.append((repr(no), "limite de nos"))
        return
    est.nos += 1
    try:
        _certifica_interno(no, est)
    except Recusa as r:
        est.recusas.append((repr(no), str(r)))


def _certifica_interno(no, est):
    # 1. kills de hi (Block 7 / 5.5(i))
    if _kill_hi(no, est):
        return
    # 2. s = 0: busca exata R2 (ignora kappa — correcao Etapa 0)
    if no.s == 0:
        if no.p_min() > no.alvo or no.p_sup() < no.alvo:
            est.mortos_R1 += 1
            return
        _busca_R2(no, est)
        return
    # 3. kills de indice
    if _kill_indice(no, est):
        return
    # 4. fecho dos expoentes fixos
    estado, pins, cofatores = fecho_fixos(no)
    if cofatores:
        est.cofatores += len(cofatores)
    if estado == "morto":
        est.mortos_fecho += 1
        return
    if estado == "pins":
        est.pins += len(pins)
        # heranca da restricao: descarta a parte-produto; mantem a
        # parte-hi so se nenhum pin for <= h (Regra 6.5 / Etapa 0).
        restricao = no.restricao
        if restricao is not None and min(pins) <= restricao[0]:
            restricao = None
        elif restricao is not None:
            restricao = (restricao[0], restricao[1], restricao[2])
            # parte-produto descartada: k passa a 0 (so hi vale)
            restricao = (restricao[0], 0, restricao[2])
        filho = No(sorted(set(no.C) | set(pins)), no.s - len(pins),
                   dict(no.fixos),
                   {**no.minimos, **{q: 2 for q in pins}},
                   no.lo, no.hi, restricao, alvo=no.alvo)
        certifica(filho, est)
        return
    # 5. lower lift
    l_novo = lower_lift(no.p_min(), no.lo, no.s, no.alvo)
    if l_novo > no.lo:
        no2 = No(no.C, no.s, dict(no.fixos), dict(no.minimos),
                 l_novo, no.hi, no.restricao, alvo=no.alvo)
        if _kill_hi(no2, est) or _kill_indice(no2, est):
            return
        no = no2
    # 6. s = 1
    if no.s == 1:
        _resolver_s1(no, est)
        return
    # 7. s = 2
    if no.s == 2:
        _trata_s2(no, est)
        return
    # 8. s >= 3
    _trata_s3(no, est)


def _trata_s3(no, est):
    """No com s >= 3: split (se aplicavel) ou banda direta."""
    B = no.B_min()
    hi = _hi_efetivo(no)
    # intervalo curto: enumera U_1 direto (mais barato que o split)
    L1 = no.T()
    topo = L1
    if hi is not None:
        topo = min(topo, hi)
    if topo is not None and topo - no.lo <= LIMITE_INTERVALO_DIRETO:
        for q in primos_no_intervalo(no.lo, topo):
            if q in no.C:
                continue
            filho = No(sorted(set(no.C) | {q}), no.s - 1,
                       dict(no.fixos), {**no.minimos, q: 2},
                       q, no.hi, None, alvo=no.alvo)
            certifica(filho, est)
        return
    if B is not None and no.lo < B - 1 and (hi is None or B - 1 < hi):
        est.splits += 1
        # (a) hi = B-1 (restricao herdada com hi = min(h, B-1))
        rest_a = no.restricao
        if rest_a is not None:
            rest_a = (min(rest_a[0], B - 1), rest_a[1], rest_a[2])
        filho_a = No(no.C, no.s, dict(no.fixos), dict(no.minimos),
                     no.lo, B - 1, rest_a, alvo=no.alvo)
        certifica(filho_a, est)
        # (b) U_1 = B, se primo e fora de C
        if B not in no.C and is_prime(B) and (hi is None or B <= hi):
            filho_b = No(sorted(set(no.C) | {B}), no.s - 1,
                         dict(no.fixos), {**no.minimos, B: 2},
                         B, no.hi, None, alvo=no.alvo)
            certifica(filho_b, est)
        # (c) lo = B (restricao inalterada)
        filho_c = No(no.C, no.s, dict(no.fixos), dict(no.minimos),
                     B, no.hi, no.restricao, alvo=no.alvo)
        certifica(filho_c, est)
        return
    # sem split (lo >= B-1, ou B indefinido): se hi estiver setado,
    # aprofundamento + 5.5(i) — exceto no de banda em que 5.5(i)
    # nunca pode disparar (ver _banda_sem_55i), que vai para o passo
    # de regiao dentro de ao_deep; sem hi, regiao direto.
    if hi is not None:
        def ao_deep(nd):
            if _kill_hi(nd, est) or _kill_indice(nd, est):
                return
            # Rota de banda (fix da recusa da familia, 2026-12-01):
            # se 5.5(i) nunca pode disparar aqui e o no e de banda
            # (lo >= B-1, i.e. U_1 > B), a rota correta e a
            # maquinaria de banda, nao a recusa. Antes, este ramo
            # recusava sempre que o intervalo restante tinha mais
            # de 2000 primos — o que acontecia no filho_c da
            # familia, cujo hi (102507527, herdado do residual) e
            # maior que o B proprio.
            if _banda_sem_55i(nd):
                passo_regiao(nd, est)
                return
            # 5.5(i) nao disparou apos aprofundar: o intervalo (lo,hi]
            # e o que resta; enumera se curto, senao recusa.
            topo2 = min(no.T() or hi, hi)
            n_primos = len(primos_no_intervalo(nd.lo, topo2))
            if n_primos > LIMITE_INTERVALO_DIRETO:
                raise Recusa(f"5.5(i) nao disparou apos aprofundar; "
                             f"{n_primos} primos em "
                             f"({nd.lo}, {topo2}]")
            for q in primos_no_intervalo(nd.lo, topo2):
                if q in nd.C:
                    continue
                filho = No(sorted(set(nd.C) | {q}), nd.s - 1,
                           dict(nd.fixos), {**nd.minimos, q: 2},
                           q, nd.hi, None, alvo=nd.alvo)
                certifica(filho, est)
        aprofundar(no, est, ao_deep)
        return
    # banda: aprofundar -> passo de regiao
    aprofundar(no, est, lambda nd: passo_regiao(nd, est))
