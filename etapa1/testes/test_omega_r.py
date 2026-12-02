#!/usr/bin/env python3
"""Testes de regressao do teto de omega_r (correcao 2026-12-02).

O que quebrou: omega_r(7, L) com L de 853 digitos — o scan ingenuo
(m_t_le) esgotou o limite em t=1000 e levantou RuntimeError, matando
as corridas do lado (b) e da familia em 2026-12-01. O teto antigo
max(40, 2+log_r(L)) nao era provado. O conserto e hibrido: exato por
levantamento (r pequeno) + teto provado Phi (r grande).

Cada teste aqui FALHA no codigo antigo e PASSA no novo:
  1. omega_r(7, L_crash) == 1010 / 1011 (o antigo levantava erro);
  2. omega_r(7, 6.6e49) == 59 (o antigo devolvia 60, a estimativa);
  3. teto_expoente nao levanta no no do crash;
  4. _tentar_par/_tentar_um_fixo com alvo impossivel retornam
     na hora (no antigo, com o teto U, travariam na enumeracao).

Roda: python3 test_omega_r.py
"""
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from nucleo import Ipa, sup, No
from prop41 import (omega_r, teto_omega_r, _omega_r_exato, _phi_max_divisor,
                    m_t_le, floor_log_r, teto_expoente)
from cert import _tentar_par, _tentar_um_fixo, Estatisticas

falhas = []


def check(cond, msg):
    if not cond:
        falhas.append(msg)
        print("FALHA:", msg)


# --- 1. os dois L do crash (extraidos dos logs /tmp/lado_b5.log e
# /tmp/familia_a_fix.log, 2026-12-01) -------------------------------
L_CRASH_LADO_B = int(
"94326776160505873204526699225310038899803443577540390076478241385354776960641830"
    "51514600108879162748923228642868282652840884655396771425808749362321209491269507"
    "47089252763058887564728615980449836586456027393551683284554410037409002948222858"
    "21276099490667054971712640033820494233473092493034589554090730569519795558553476"
    "49989720903817337561118579433845413194720809445425566301433915297549546838501535"
    "95868952486116263956415668066857021391796245753569769173572178873219703139026645"
    "36864534009691293684387591141517931925276594591925554776514927017606825945993183"
    "95763632636465097930435016358976602737004192241632612745179180772225658606188787"
    "46450344961416153984612153293123139490946105415674982957759473193104045891741843"
    "94000627575876095550574537179800603381490494916496353787861828470190240925330175"
    "67064093286332629948975641893864278031497652335986329"
)
L_CRASH_FAMILIA = int(
"40030802530115584071770684997832293383321200592345229538989782351549633798409252"
    "83875567894253328099391540365492465063643494569246006010528395302027080207597283"
    "20607479183835064633441436862442428459886350283925462920513109992289589576201177"
    "80484941557132547225533535338529000626617186807324269715525332022554225291996292"
    "64547295810865034859318027903582876817176314950819862517758924723070108232620582"
    "90049985254947678672566054509040158882044570265002306413776721636742691129507347"
    "74130619512997153048958575978713578283637631848349910926292559754206439030814564"
    "02254209773550071367107921691747173659789950180828281843365943674223429922548541"
    "97452752664208115022194798913854661591699279081415537776978706205769491555613427"
    "35642179273010866999966893987090995339933040752765705922024640373488788241415713"
    "4636717042744503650880729723506146117086234650220186881"
)

t0 = time.time()
w_b = omega_r(7, L_CRASH_LADO_B)
w_f = omega_r(7, L_CRASH_FAMILIA)
print(f"crash lado (b): omega_r(7, L) = {w_b} ({time.time()-t0:.2f}s)")
print(f"crash familia: omega_r(7, L) = {w_f}")
check(w_b == 1010, f"omega_r(7, L_lado_b) = {w_b}, esperado 1010")
check(w_f == 1011, f"omega_r(7, L_familia) = {w_f}, esperado 1011")
check(teto_omega_r(7, L_CRASH_LADO_B) == 2020,
      "teto provado Phi(7)=2: U deve ser 2020")
check(w_b <= teto_omega_r(7, L_CRASH_LADO_B), "exato acima do teto provado")

# --- 2. contraexemplo da Etapa 0: omega_r(7, 6.6e49) = 59, nao 60 ---
w59 = omega_r(7, 66 * 10 ** 48)
print(f"omega_r(7, 6.6e49) = {w59} (estimativa antiga: 60)")
check(w59 == 59, f"omega_r(7, 6.6e49) = {w59}, esperado 59")

# --- 3. diferencial levantamento vs scan ingenuo --------------------
def omega_ingenuo(r, L):
    t = 1
    while True:
        res = m_t_le(r, t + 1, L)
        if res is True:
            t += 1
        elif res is False:
            return t
        else:
            return None

div = 0
n = 0
for r in (5, 7, 11, 13, 17, 19, 23, 29, 31):
    for k in (1, 2, 3, 5, 8, 10, 15, 20, 30):
        L = 10 ** k
        a = _omega_r_exato(r, L, teto_omega_r(r, L))
        b = omega_ingenuo(r, L)
        n += 1
        if a != b:
            div += 1
            print(f"divergencia r={r} L=10^{k}: levantamento={a} ingenuo={b}")
check(div == 0, f"levantamento diverge do ingenuo em {div}/{n} casos")
print(f"diferencial levantamento x ingenuo: {n} casos, {div} divergencias")

# --- 4. teto Phi: omega_r <= U em muitos casos; lema m_t -----------
import math
import random
rng = random.Random(999)
bad = 0
n = 0
for r in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
    ph = _phi_max_divisor(r)
    for t in range(1, 9):
        mt = min(pow(y, r ** (t - 1), r ** t) for y in range(2, r))
        if (t / ph) * math.log(r) > math.log(mt + 1) + 1e-9:
            bad += 1
            print(f"lema falhou r={r} t={t} Phi={ph} m_t={mt}")
        n += 1
    for _ in range(8):
        L = rng.randint(2, 10 ** rng.randint(1, 40))
        w = omega_r(r, L)
        U = teto_omega_r(r, L)
        if w > U:
            bad += 1
            print(f"teto falhou r={r} L={L} w={w} U={U}")
        n += 1
check(bad == 0, f"teto Phi falhou em {bad}/{n} checagens")
print(f"teto Phi: {n} checagens, {bad} falhas")

# --- 5. r grande: devolve o teto provado U, nunca a estimativa ------
r_grande, L_grande = 102507541, 10 ** 600
U_grande = teto_omega_r(r_grande, L_grande)
w_grande = omega_r(r_grande, L_grande)
print(f"omega_r({r_grande}, 10^600) = {w_grande} (U provado = {U_grande}; "
      f"estimativa antiga = {max(40, 2 + floor_log_r(L_grande + 1, r_grande))})")
check(w_grande == U_grande,
      "r grande deve devolver o teto provado U, nao a estimativa")

# --- 6. teto_expoente nao levanta no no do crash --------------------
C = [5, 7, 11, 13, 31, 97, 52361]
B = 102507528
no_crash = No(C, 3, {5: 2}, {p: 2 for p in C}, B)
A_crash = teto_expoente(no_crash, 7, [L_CRASH_LADO_B] * 3)
print(f"teto_expoente(no, 7, [L_crash]*3) = {A_crash}")
check(isinstance(A_crash, int) and A_crash > 0,
      f"teto_expoente levantou ou devolveu {A_crash}")

# --- 7. guardas de alvo no passo s=2 ---------------------------------
from sympy import nextprime
est = Estatisticas()
U1 = int(nextprime(B))
U2 = int(nextprime(U1 + 1))
no_s2 = No(C, 2, {5: 2}, {p: 2 for p in C}, B)
# alvo = 9/5 >> sup(U1)*sup(U2) ~ 1+2e-8: sem solucao, retorno imediato.
t0 = time.time()
_tentar_par(no_s2, est, Fraction(1, 1), {}, U1, U2, 400_000_000, 10 ** 17,
            [0])
dt = time.time() - t0
print(f"_tentar_par alvo impossivel: {dt:.2f}s, amigos={est.amigos}")
check(dt < 5.0, f"_tentar_par travou ({dt:.1f}s) com alvo impossivel")
check(est.amigos == [], "_tentar_par achou amigo com alvo impossivel")
q = int(nextprime(B))
t0 = time.time()
_tentar_um_fixo(no_s2, est, Fraction(1, 1), {}, q, 400_000_000, 10 ** 17,
                400_000_000, None, [0])
dt = time.time() - t0
print(f"_tentar_um_fixo alvo impossivel: {dt:.2f}s, amigos={est.amigos}")
check(dt < 5.0, f"_tentar_um_fixo travou ({dt:.1f}s) com alvo impossivel")
check(est.amigos == [], "_tentar_um_fixo achou amigo com alvo impossivel")

# --- 8. tetos sob demanda em _trata_s2 --------------------------------
# Sem a avaliacao preguicosa, a fatia B..B+500 levava 50.8 s (o teto
# exato de 52361, ~1.5 s, era pago em todos os nos s=2 sem nunca ser
# usado — o DFS poda no primeiro primo). Com ela, ~2 s e o teto de
# 52361 nunca e calculado. O veredito tem de ser o mesmo.
import cert as _cert
import prop41 as _prop41
_chamadas = []
_orig_teto = _prop41.teto_expoente


def _teto_contado(no_, r_, L_):
    _chamadas.append(r_)
    return _orig_teto(no_, r_, L_)


_prop41.teto_expoente = _teto_contado
_cert.teto_expoente = _teto_contado
from cert import Estatisticas as _Est, certifica as _certifica
no_fatia = No(C, 3, {5: 2}, {p: 2 for p in C}, B, B + 500)
est_fatia = _Est()
t0 = time.time()
_certifica(no_fatia, est_fatia)
dt = time.time() - t0
_prop41.teto_expoente = _orig_teto
_cert.teto_expoente = _orig_teto
print(f"fatia B..B+500: {dt:.1f}s, amigos={est_fatia.amigos}, "
      f"recusas={len(est_fatia.recusas)}, teto(52361) chamado "
      f"{_chamadas.count(52361)}x")
check(dt < 30.0, f"fatia B..B+500 lenta: {dt:.1f}s (sem teto preguicoso?)")
check(est_fatia.amigos == [] and len(est_fatia.recusas) == 0,
      "fatia B..B+500 mudou de veredito")
check(_chamadas.count(52361) == 0,
      f"teto de 52361 calculado {_chamadas.count(52361)}x (devia ser 0)")

# --- 9. orcamento: r~10^6 com L grande usa o exato, nao o teto U ----
# O caso C do teste de plantados travava: no no s=2 C=(5,7,1000003,
# 1000033), L2 de 67 digitos, o custo do levantamento e
# 1000003*(floor_log+1) = 1.2*10^7 pows — logo acima do orcamento
# antigo (10^7) — e omega_r devolvia U=12.000.012; o teto A ficava
# 12.000.018 e o DFS enumerava expoentes ate A, fatorando sigma(p^a)
# com milhares de digitos (a=418..462, 1-2 s cada). Com o orcamento
# em 5*10^7, o exato e calculado (12) e o caso C passa. LENTO (~100 s):
# e o preco da exatidao para r~10^6; o cache de sequencia faz ser
# uma vez por r. Falha no codigo antigo (devolve U).
t0 = time.time()
w_caso_c = omega_r(1000003, 10 ** 66)
dt_caso_c = time.time() - t0
print(f"omega_r(1000003, 10^66) = {w_caso_c} ({dt_caso_c:.1f}s; "
      f"U provado = {teto_omega_r(1000003, 10 ** 66)})")
check(w_caso_c == 12, f"omega_r(1000003, 10^66) = {w_caso_c}, esperado 12")
check(w_caso_c < teto_omega_r(1000003, 10 ** 66),
      "orcamento devolveu o teto U em vez do exato (caso C)")

print(f"test_omega_r: {'OK' if not falhas else f'{len(falhas)} FALHAS'}")
sys.exit(1 if falhas else 0)
