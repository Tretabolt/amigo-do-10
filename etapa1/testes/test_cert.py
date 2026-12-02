#!/usr/bin/env python3
"""Testes do certifier (Etapa 1). Roda: python3 test_cert.py

Forca bruta INDEPENDENTE (enumeracao direta de I(N) == alvo, com
tetos calculados aqui a partir das definicoes, nunca de cert.py):
  * s=0 (R2), s=1 e s=2 com alvo 9/5;
  * s=3 pequeno (C=[5,7]) — banda estreita, maquinaria ativa;
  * amigo plantado s=2 (alvo sintetico);
  * regressao da correcao do Lema 5.5(ii) (Etapa 0): o no
    N0 = 5^2*7^2 com hi=7 NAO pode ser morto por kappa.
"""
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0].rsplit("/", 1)[0])
from nucleo import TARGET, Ipa, sup, primes_upto, No, is_prime
from cert import certifica, Estatisticas, _resolver_U_por_alvo


def rodar(no):
    est = Estatisticas()
    certifica(no, est)
    return est

falhas = []


def check(cond, msg):
    if not cond:
        falhas.append(msg)
        print("FALHA:", msg)


def tetos_lema56(no):
    """Tetos L_i do Lema 5.6, calculados aqui a partir da definicao:
    R = alvo/p_min; m* = denominador de (R-1) em termos minimos;
    L_1 = 1 + (s-1)*m*; L_{t+1} = 1 + 2*(s-t)*m*prod_{i<=t} L_i."""
    R = no.alvo / no.p_min()
    m = (R - 1).denominator
    L = []
    prod = 1
    for t in range(no.s):
        L.append(1 + 2 * (no.s - t) * m * prod if t else 1 + (no.s - 1) * m)
        prod *= L[-1]
    return L


# --- 1. s=0 (R2): I(5^2) != 9/5 -> sem amigo ---
no = No([5], 0, {5: 2}, {5: 2}, 5)
est = rodar(no)
check(est.amigos == [] and len(est.recusas) == 0,
      f"s=0: amigos={est.amigos} recusas={len(est.recusas)}")
check(est.nos >= 1, "s=0: nenhum no contado")

# --- 2. s=1, alvo 9/5, vs forca bruta U<=10^6, a<=30 ---
no = No([5], 1, {5: 2}, {5: 2}, 5)
est = rodar(no)
bf = []
for U in primes_upto(10 ** 6):
    if U <= 5:
        continue
    for a in range(2, 32, 2):
        if Ipa(5, 2) * Ipa(U, a) == TARGET:
            bf.append(5 ** 2 * U ** a)
check(est.amigos == bf and len(est.recusas) == 0,
      f"s=1: cert={est.amigos} brute={bf} recusas={len(est.recusas)}")
print(f"s=1: nos={est.nos} amigos={len(est.amigos)} recusas={len(est.recusas)}")

# --- 3. s=2, alvo 9/5, vs forca bruta no teto do Lema 5.6 ---
no = No([5], 2, {5: 2}, {5: 2}, 5)
L = tetos_lema56(no)
print(f"s=2: tetos Lema 5.6 = {L}")
est = rodar(no)
# forca bruta: U1 <= L1, U2 <= L2, a em {2,4,...,40}
vals1 = []
for U in primes_upto(L[0]):
    if U <= 5:
        continue
    for a in range(2, 42, 2):
        vals1.append((U, a, Ipa(U, a)))
vals2 = []
for U in primes_upto(L[1]):
    if U <= 5:
        continue
    for a in range(2, 42, 2):
        vals2.append((U, a, Ipa(U, a)))
alvo_restante = TARGET / Ipa(5, 2)
bf = []
tab2 = {}
for U, a, v in vals2:
    tab2.setdefault(v, []).append((U, a))
for U1, a1, v1 in vals1:
    resto = alvo_restante / v1
    if resto in tab2:
        for U2, a2 in tab2[resto]:
            if U2 > U1:
                bf.append(5 ** 2 * U1 ** a1 * U2 ** a2)
check(sorted(est.amigos) == sorted(bf) and len(est.recusas) == 0,
      f"s=2: cert={est.amigos} brute={bf} recusas={len(est.recusas)}")
print(f"s=2: nos={est.nos} amigos={len(est.amigos)} recusas={len(est.recusas)}")

# --- 4. s=3 pequeno (C=[5,7,31], lo=7, piso 7^4): fecha por
# enumeracao direta + sup-kill, SEM a maquinaria da banda.
# (T = 1+2s/delta e pequeno (30) em nos 9/5 nao-quase-justos, logo
# a enumeracao direta (limite 2000) e o caminho correto e mais
# barato; a banda so e necessaria em nos quase-justos, como o
# residual, onde T ~ 6e8. O teste aqui verifica o fechamento e a
# forca bruta restrita, nao a banda.) ---
no = No([5, 7, 31], 3, {5: 2}, {5: 2, 7: 4, 31: 2}, 7)
est = rodar(no)
print(f"s=3 pequeno: nos={est.nos} amigos={len(est.amigos)} "
      f"recusas={len(est.recusas)}")
check(est.amigos == [] and len(est.recusas) == 0,
      f"s=3 pequeno: amigos={est.amigos} recusas={len(est.recusas)}")
# forca bruta restrita (U<=200, a em {2,4,6})
bf3 = []
vals = []
for U in primes_upto(200):
    if U <= 7:
        continue
    for a in (2, 4, 6):
        vals.append((U, a, Ipa(U, a)))
alvo3 = TARGET / (Ipa(5, 2) * Ipa(7, 4) * Ipa(31, 2))
tab = {}
for U, a, v in vals:
    tab.setdefault(v, []).append((U, a))
for i, (U1, a1, v1) in enumerate(vals):
    for U2, a2, v2 in vals:
        if U2 <= U1:
            continue
        resto = alvo3 / (v1 * v2)
        if resto in tab:
            for U3, a3 in tab[resto]:
                if U3 > U2:
                    bf3.append((U1, a1, U2, a2, U3, a3))
check(bf3 == [], f"s=3 restrito: forca bruta achou {bf3}")

# --- 5. amigo plantado s=2 (alvo sintetico) ---
N_plantado = 5 ** 2 * 7 ** 2 * 11 ** 2
tau = Ipa(5, 2) * Ipa(7, 2) * Ipa(11, 2)
no = No([5], 2, {5: 2}, {5: 2}, 5, alvo=tau)
est = rodar(no)
check(est.amigos == [N_plantado] and len(est.recusas) == 0,
      f"plantado s=2: amigos={est.amigos} recusas={len(est.recusas)}")

# --- 6. regressao Lema 5.5(ii) (Etapa 0): N0 = 5^2*7^2, hi=7 ---
tau0 = Ipa(5, 2) * Ipa(7, 2)
no = No([5], 1, {5: 2}, {5: 2}, 5, hi=7, alvo=tau0)
est = rodar(no)
check(est.amigos == [5 ** 2 * 7 ** 2] and len(est.recusas) == 0,
      f"5.5(ii): amigos={est.amigos} recusas={len(est.recusas)} "
      "(o no NAO pode ser morto por kappa)")

# --- 7. regressao Lema 5.5(ii), sitio R2 (Etapa 1): no s=0 com
# hi/restricao NAO pode ser morto por kappa — a busca exata R2 tem
# de rodar e encontrar o amigo. Antes da correcao em _kill_hi, o
# no com hi=7 morria em mortos_hi e perdia o amigo 148225.
# (Furo M3 dos testes de mutacao: nenhum teste chegava a R2 com
# kappa; este teste fecha o furo — revertendo a correcao, ele falha.)
N7 = 5 ** 2 * 7 ** 2 * 11 ** 2
tau7 = Ipa(5, 2) * Ipa(7, 2) * Ipa(11, 2)
no = No([5, 7, 11], 0, {5: 2}, {5: 2, 7: 2, 11: 2}, 5, hi=7, alvo=tau7)
est = rodar(no)
check(est.amigos == [N7] and len(est.recusas) == 0,
      f"5.5(ii) R2 com hi: amigos={est.amigos} recusas={len(est.recusas)}")
no = No([5, 7, 11], 0, {5: 2}, {5: 2, 7: 2, 11: 2}, 5,
        restricao=(7, 0, Fraction(1, 1)), alvo=tau7)
est = rodar(no)
check(est.amigos == [N7] and len(est.recusas) == 0,
      f"5.5(ii) R2 com kappa: amigos={est.amigos} "
      f"recusas={len(est.recusas)}")

# --- 8. regressao da recusa da familia (2026-12-01): no de banda
# com hi setado em que 5.5(i) nunca pode disparar.
# Mecanismo: o filho_c da familia tem lo = B_proprio e hi = 102507527
# (herdado do residual); p_sup*I(hi^2) < 9/5 por 1.3e-9 (52363) a
# 4.7e-8 (52433), logo nenhum aprofundamento faz 5.5(i) disparar e o
# codigo antigo recusava ("5.5(i) nao disparou apos aprofundar").
# O fix (_banda_sem_55i + cap da listagem em min(h, hi)) manda o no
# para a maquinaria de banda. O no truncado abaixo reproduz a recusa
# no codigo antigo (5522 primos > limite 2000) e fecha com o fix.
#
# NOTA DE CUSTO: o passo de regiao real e caro demais para a suite
# (os filhos exatos fazem fecho sobre sigma(p^a) com a grande — o
# mesmo custo que a corrida do lado (b) moe ha 1h; a 1a versao
# deste teste estourou 15 min presa nele). Por isso 8a verifica o
# ROTEAMENTO com o passo de regiao substituido por stub, e 8b valida
# a LISTAGEM real (capturando a cauda sem rodar os filhos exatos)
# contra a enumeracao direta. O fechamento real da familia e
# verificado pela re-execucao de rodar_familia_a.py (fora da suite).
import cert as _cert_mod
from nucleo import I_B2, primos_no_intervalo

C_FAM = [5, 7, 11, 13, 31, 97, 52363]
B_FAM = 95375723  # B_min proprio do no 52363 (primo? False)


def _no_fam(hi):
    return No(C_FAM, 3, {5: 2}, {p: 2 for p in C_FAM}, B_FAM, hi)


# 8a. roteamento: no truncado (lo=B, hi=B+100000) vai para o passo
# de regiao (nao recusa). No codigo pre-fix este no recusa (sonda C:
# "5.5(i) nao disparou apos aprofundar; 5522 primos").
no_trunc = _no_fam(B_FAM + 100000)
check(_cert_mod._banda_sem_55i(no_trunc),
      "8a: _banda_sem_55i devia ser True no no truncado")
check(no_trunc.p_sup() * I_B2(B_FAM + 100000) <= TARGET,
      "8a: p_sup*I(hi^2) devia ser <= 9/5 no no truncado")
chamadas_regiao = []
_orig_regiao = _cert_mod.passo_regiao
try:
    _cert_mod.passo_regiao = lambda no, est: chamadas_regiao.append(no)
    est = rodar(no_trunc)
finally:
    _cert_mod.passo_regiao = _orig_regiao
print(f"8a roteamento: passo_regiao chamado {len(chamadas_regiao)}x, "
      f"amigos={len(est.amigos)} recusas={len(est.recusas)}")
check(len(chamadas_regiao) >= 1 and est.amigos == []
      and len(est.recusas) == 0,
      f"8a: chamadas={len(chamadas_regiao)} amigos={est.amigos} "
      f"recusas={est.recusas}")

# 8b. validacao cruzada da listagem (com o cap min(h, hi)) contra a
# enumeracao direta, no no truncado hi=B+3000 (~163 primos; largura
# 3000 > limite 2000, logo o atalho de intervalo curto nao dispara
# e o no passa por ao_deep). A cauda e capturada rodando o passo de
# regiao real com certifica stubado (filhos exatos pulados) e a
# listagem stubada (so captura); depois a listagem REAL roda nas
# caudas capturadas e seus amigos sao comparados com os da
# enumeracao direta (caminho antigo, fallback desligado e limite
# levantado). q_listados tem de ser exatamente o numero de primos
# em (B, B+3000] por cauda — sem o cap, h ~ 1.9e8 listaria milhoes.
no_x = _no_fam(B_FAM + 3000)
n_primos_x = len(primos_no_intervalo(B_FAM, B_FAM + 3000))
caudas = []
nao_banda = []


def _captura(nd):
    if not _cert_mod._banda_sem_55i(nd):
        nao_banda.append(nd)
        return
    oc = _cert_mod.certifica
    ol = _cert_mod.listagem_saturada
    try:
        _cert_mod.certifica = lambda a, b: None
        _cert_mod.listagem_saturada = lambda a, b: caudas.append(a)
        _cert_mod.passo_regiao(nd, Estatisticas())
    finally:
        _cert_mod.certifica = oc
        _cert_mod.listagem_saturada = ol


_oc = _cert_mod.certifica
try:
    _cert_mod.certifica = lambda a, b: None
    _cert_mod.aprofundar(no_x, Estatisticas(), _captura)
finally:
    _cert_mod.certifica = _oc
print(f"8b captura: {len(caudas)} cauda(s), "
      f"{len(nao_banda)} folha(s) nao-banda")
check(len(caudas) >= 1 and len(nao_banda) == 0,
      f"8b captura: caudas={len(caudas)} nao_banda={len(nao_banda)}")
est_list = Estatisticas()
for cauda in caudas:
    _cert_mod.listagem_saturada(cauda, est_list)
print(f"8b listagem: q_listados={est_list.q_listados} "
      f"sobrevivem={est_list.q_sobrevivem} livres={est_list.q_livres} "
      f"amigos={est_list.amigos} recusas={len(est_list.recusas)}")
check(est_list.q_listados == len(caudas) * n_primos_x,
      f"8b: q_listados={est_list.q_listados} esperado "
      f"{len(caudas) * n_primos_x} (cap min(h,hi) violado?)")
_orig_fb = _cert_mod._banda_sem_55i
_orig_lim = _cert_mod.LIMITE_INTERVALO_DIRETO
try:
    # Fallback desligado (caminho antigo) e limite levantado, para
    # que ao_deep enumere em vez de recusar caso o no chegue la.
    _cert_mod._banda_sem_55i = lambda no: False
    _cert_mod.LIMITE_INTERVALO_DIRETO = 100000
    est_enum = rodar(_no_fam(B_FAM + 3000))
finally:
    _cert_mod._banda_sem_55i = _orig_fb
    _cert_mod.LIMITE_INTERVALO_DIRETO = _orig_lim
print(f"8b enumeracao: nos={est_enum.nos} amigos={est_enum.amigos} "
      f"recusas={len(est_enum.recusas)}")
# Guarda: a enumeracao tem de ter resolvido de fato os ~163 primos
# (nos >= 100). NOTA: com o limite levantado, o caminho antigo
# enumera pelo atalho de intervalo curto de _trata_s3 (3000 <=
# 100000), nao por ao_deep — por isso _banda_sem_55i nao e chamado
# aqui; a validacao continua sendo a comparacao de amigos abaixo.
check(est_enum.nos >= 100,
      f"8b: enumeracao nao resolveu os primos (nos={est_enum.nos})")
check(sorted(est_list.amigos) == sorted(est_enum.amigos)
      and len(est_list.recusas) == 0 and len(est_enum.recusas) == 0,
      f"8b: listagem={est_list.amigos}/{len(est_list.recusas)} "
      f"enum={est_enum.amigos}/{len(est_enum.recusas)}")

# 9. Regressao do break invertido em _resolver_U_por_alvo (02/12/2026):
# I(U^a) CRESCE com a, entao o laco so pode parar quando v > alvo.
# O codigo antigo tinha `if v < alvo: break` e so funcionava com a=2,
# perdendo amigos cujo primo resolvido tem expoente > 2 (falso negativo
# no papel 1 de _tentar_um_fixo). Verificado: antes do conserto devolvia
# None nos dois primeiros casos; depois, 7 e 11.
check(_resolver_U_por_alvo(Ipa(7, 4), 5, 100, None) == 7,
      "9: _resolver_U_por_alvo(Ipa(7,4)) deveria ser 7 (a=4)")
check(_resolver_U_por_alvo(Ipa(11, 6), 5, 100, None) == 11,
      "9: _resolver_U_por_alvo(Ipa(11,6)) deveria ser 11 (a=6)")
check(_resolver_U_por_alvo(Ipa(7, 2), 5, 100, None) == 7,
      "9: _resolver_U_por_alvo(Ipa(7,2)) deveria ser 7 (a=2)")
check(_resolver_U_por_alvo(Fraction(1, 1), 5, 100, None) is None,
      "9: alvo impossivel deveria devolver None")

print(f"test_cert: {'OK' if not falhas else f'{len(falhas)} FALHAS'}")
sys.exit(1 if falhas else 0)
