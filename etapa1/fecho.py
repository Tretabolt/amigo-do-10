#!/usr/bin/env python3
"""Etapa 1 — fecho (R3) e cofatores (Regras 6.11/6.12).

Quando um expoente de um primo conhecido p e fixado em a, sigma(p^a)
e fatorado peca por peca (sigma(p^a) = prod_{d | a+1} Phi_d(p)):
todo primo novo fora de C u primos(num(alvo)) e um pin — um primo de
S que o no ainda nao conhecia. (Para alvo 9/5, primos(num) = {3}.)

  * pin <= lo: contradiz o invariante (todo primo de S <= lo ja esta
    em C) => no VAZIO.
  * pin > lo: o primo entra em C, s diminui de 1, e seu expoente
    fica LIVRE com piso 2 (o fecho nao fixa o expoente do pin).
  * se uma peca nao fatora dentro do orcamento, o resto vira um
    COFATOR: ele contem >= 2 primos desconhecidos (Regra 6.11: um
    cofator conta por 2 na contagem de slots; se #pins + 2*#cofatores
    > s, o no morre). Um cofator nunca e tratado como primo nem
    como 1 — e informacao a menos, nunca informacao errada.

O fecho total (Lema do fecho total, solitary10) NAO e usado aqui
como kill: ele exigiria que TODOS os expoentes estivessem fixos e
nenhuma peca sem fatorar — condicao que o certifier verifica
separadamente no s=0 (busca exata R2). O que o fecho faz aqui e
apenas revelar pins/cofatores de expoentes fixos.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from nucleo import fatorar, pecas_sigma


def fecho_sigma(p, a, conhecidos):
    """Fatora sigma(p^a) peca por peca.

    conhecidos: conjunto de primos ja em C u {3} (nao sao pins).
    Devolve (pins: set[int], cofatores: [int], sem_fecho: int):
    pins = primos novos (fora de conhecidos); cofatores = restos
    compostos nao fatorados; sem_fecho = nº de pecas que nao puderam
    ser fatoradas (== len(cofatores) aqui, mantido para compatibilidade
    com a contagem da Regra 6.11).
    """
    pins = set()
    cofatores = []
    for d, phi in pecas_sigma(p, a):
        if phi == 1:
            continue
        fatores, resto = fatorar(phi)
        for q in fatores:
            if q not in conhecidos:
                pins.add(q)
        for r in resto:
            cofatores.append(r)
    return pins, cofatores, len(cofatores)


def fecho_fixos(no):
    """Aplica o fecho a todos os expoentes fixos do no.

    Devolve (estado, pins, cofatores):
      estado = 'ok' | 'morto' | 'pins'
      'morto': algum pin <= lo, ou #pins + 2*#cofatores > s
               (Regra 6.11), ou um pin repetido/inconsistente.
      'pins': ha pins > lo — o chamador deve criar o filho com
              C' = C u pins, s' = s - #pins.
      'ok': nenhum pin e nenhum cofator.
    Os cofatores de primos DISTINTOS podem compartilhar primos; a
    contagem #pins + 2*#cofatores e conservadora (um cofator tem
    >= 2 primos desconhecidos, mas dois cofatores podem ter primos
    em comum — contar 2 cada um so pode matar um no que ja estava
    morto pela contagem exata? NAO: contar a mais pode matar um no
    vivo. Por isso esta funcao NAO mata por cofatores compartilhados:
    ela so mata se #pins + 2*#cofatores > s E os cofatores forem
    provadamente coprimos entre si e com os pins (verificado por
    gcd). Caso contrario, devolve os cofatores para o chamador
    decidir (o certifier os registra e segue sem matar).
    """
    conhecidos = set(no.C) | set(no.primos_num_alvo())
    pins = set()
    cofatores = []
    for p, a in sorted(no.fixos.items()):
        ps, cs, _ = fecho_sigma(p, a, conhecidos | pins)
        pins |= ps
        cofatores.extend(cs)
    if pins and min(pins) <= no.lo:
        return "morto", pins, cofatores
    if len(pins) > no.s:
        return "morto", pins, cofatores
    # cofatores: so contam se forem coprimos dois a dois e com os pins
    # (cada um contribui >= 2 primos desconhecidos DISTINTOS).
    import math
    todos = list(cofatores)
    coprimos = True
    for i in range(len(todos)):
        for j in range(i + 1, len(todos)):
            if math.gcd(todos[i], todos[j]) > 1:
                coprimos = False
        for q in pins:
            if todos[i] % q == 0:
                coprimos = False
    if coprimos and len(pins) + 2 * len(cofatores) > no.s:
        return "morto", pins, cofatores
    if pins:
        return "pins", pins, cofatores
    return "ok", pins, cofatores
