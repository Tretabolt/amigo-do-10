# Etapa 1 — o nó residual (reprodução de Fifka, arXiv:2611.28126)

Implementação independente, em Python puro (stdlib + sympy só nos
testes), da maquinaria da banda do §6 do preprint — a partir do
artigo e das nossas próprias provas da Etapa 0. **Não lemos, não
baixamos e não rodamos código de Fifka.** Não tocamos em
`~/workspace/solitary10` (referência somente leitura).

## O nó residual

C = [5, 7, 11, 13, 31, 97, 52361], s = 3, fixos = {5: 2}, hi = None.
É onde o solitary10 parou (PHASE_1.md §8.8): o split do Bloco 7
(B = 102.507.528) fecha o lado (a); no lado (b), U₁ > B, o teto de
expoente precisa de teto para TODOS os desconhecidos e com três não
há nenhum. Restava enumerar U₁ em (102.507.528, 615.045.164] —
~26 milhões de primos, cada um com sua subárvore s = 2.

Âncoras (exatas, verificadas): p_min = 1,7925253124043816;
p_sup = 63452159381/35251200000 ≈ 1,79999998244;
R−1 = 619/63452159381 ≈ 9,755e−9; B_min = 102.507.528;
T = L₁ = 615.045.164; τ ≈ 7,16e−28; expoentes aprofundados
{7:32, 11:26, 13:24, 31:18, 97:14, 52361:6}; h_sat = 205.015.056.

## Arquivos

- `nucleo.py` — aritmética exata (Ipa, sup, I_B2, sigma_pa, vr),
  primos (crivo, Miller-Rabin determinístico < 2⁶⁴, crivo por
  intervalo), fatoração limitada (trial division + Pollard rho
  próprio, com cofator explícito), peças ciclotômicas
  (σ(p^a) = ∏_{d|a+1, d>1} Φ_d(p)), classe `No` (alvo
  parametrizável; default 9/5), lower lift, teste inteiro (Lema 6.7).
- `prop41.py` — Prop. 4.1: teto de expoente GENERALIZADO (§10 da
  Etapa 0: P_extra = primos de num(alvo), c_r = −v_r(alvo); para
  alvo 9/5 coincide exatamente com o teto do programa) + teste
  forte D1 (mata as 3 variantes erradas de teto).
- `fecho.py` — fecho R3: fatora σ(p^a) peça por peça; pin = primo
  novo fora de C ∪ primos(num alvo); cofator nunca é tratado como
  primo nem como 1.
- `cert.py` — o certificador recursivo: kills (R1, sup, 5.5(i)/hi),
  busca exata R2 (ignora κ — correção do Lema 5.5(ii) da Etapa 0),
  s=1 por busca de alvo, s=2 (tetos do Lema 5.6 + Prop. 4.1, DFS
  com poda pelo fecho), s≥3 (split do Bloco 7, aprofundamento com
  τ = 1/(nf·T³), passo de região Regra 6.5, listagem saturada com
  o teste inteiro). `Recusa` = "não consigo fechar este nó"
  (nunca um kill); uma recusa não prova nada.
- `rodar_residual.py` — roda o nó residual nos dois lados e imprime
  as contagens (q mortos pelo teste inteiro por estágio, amigos,
  recusas). Aceita `--lado a|b`, `--processos N`.
- `testes/` — suíte (ver `testes/run_all.py`).

## Como rodar

```bash
cd ~/workspace/fifka-reproducao/etapa1
python3 testes/run_all.py            # toda a suíte
python3 rodar_residual.py            # nó residual, dois lados
python3 rodar_residual.py --lado a   # só o lado (a)
```

## As duas correções da Etapa 0, como código

1. **Lema 5.5(ii), 2ª frase, é FALSA como escrita** (contraexemplo
   N₀ = 5²·7², C = {5}, s = 1, κ = h = 7). Quando todos os
   desconhecidos estão fixos, o código descarta κ e roda a busca
   exata (R2). Nenhum nó é morto por essa frase. Teste de regressão
   em `testes/test_cert.py`.
2. **O teste literal de teto do §10 é falso em N arbitrário**
   (falha 5.079/9.000 instâncias). O código usa o teto
   generalizado A_τ e o teste forte D1. Teste em
   `testes/test_prop41.py` (1.099 configurações; V1 = 861, V2 = 136,
   V3 = 997 refutações; 0 falhas do correto).

## Correções e otimizações desta sessão (2026-12-01)

Além das duas correções da Etapa 0, a corrida do nó residual
exigiu três acertos (todos com teste):

1. **`omega_r` / `w_r` (prop41.py).** `m_t` varria y ∈ [2, r) —
   inviável para primos desconhecidos ~10¹⁰ — e `w_r` construía
   q^(r−1) inteiro (~10⁵ dígitos). Agora `omega_r` usa saída
   antecipada (`m_t_le`, tri-estado: True/False/None), com atalho
   exato para L < r e orçamento de scan (exato para r ≤ 200002;
   acima, None → superestimativa segura max(40, 2+log_r(L)),
   que só alarga o teto, nunca perde amigo); `w_r` usa potências
   modulares. O cap 40 de `omega_r` era falso para L grande
   (omega_r(7, 6,6·10⁴⁹) = 63) — cap agora 1000. Verificado:
   `omega_r` novo == exato (casos pequenos) e `w_r` modular ==
   `vr` direto.
2. **Fatoração limitada (nucleo.py).** Pollard rho com 200 mil
   iterações × 6 sementes gastava até 17 s por peça ciclotômica
   tentando fatorar cofatores impossíveis; agora 20 mil × 3
   (rho só acha fator ≤ ~10¹⁰; o resto vira cofator, Regra 6.11).
   E `fatorar` exclui potências de primo do cofator (Def. 6.9:
   q^k tem 1 primo distinto, não ≥ 2 — sem isso a Regra 6.11
   contaria 2 onde há 1).
3. **Poda por cofator no DFS s=2 (cert.py).** O DFS ignorava os
   cofatores; agora aplica a Regra 6.11 corrigida (com o cheque
   de gcd que a Etapa 0 exige): se os cofatores são dois a dois
   coprimos e coprimos com os pins, #externos + 2·#cofs > 2 poda.
   Filho s=2 de 7¹²: 38,2 s → 6,5 s.
4. **Fallback R ≤ 1 (cert.py).** Dois nós do lado (a) têm
   p_sup ≥ 9/5 por ~10⁻⁷ (R ≤ 1) e o Lema 5.6 não define L₁/L₂.
   Com hi definido, usa-se L₁ = L₂ = hi (+1 onde o limite é
   exclusivo) — válido, pois os desconhecidos são ≤ hi e ω_r
   cresce com L. Sem hi, ainda recusa.
5. **`_kill_hi` com s = 0 (cert.py) — a correção do Lema 5.5(ii)
   estava INCOMPLETA.** O passo 2 rodava R2 ignorando κ, mas o
   passo 1 matava todo nó s=0 com hi antes de R2 rodar (amigo
   5²·7²·11² = 148225 com hi=7 perdido). Agora `_kill_hi`
   retorna False para s=0. Teste 7 em `testes/test_cert.py`
   (s=0 com hi e com κ) fecha o furo M3 das mutações.

6. **Ordem ímpar sem fatorar (prop41.py).** `exponent_bound`
   usava `n_order(q, r)` do sympy, que fatora r−1 — para
   r ~ 10¹³⁰ (pin do fecho de 7¹³⁰), inviável: um único
   `teto_expoente` levou 425,7 s. Agora `ordem_impar(q, r)`:
   ord_r(q) é ímpar ⟺ q^m ≡ 1 (mod r), m = parte ímpar de r−1
   — uma única potência modular. Verificado por diferencial
   contra `n_order` (0 divergências, r < 500). Nó 13⁴⁰/7¹³⁰:
   425,7 s → 21,3 s.
7. **Corte de custo em `m_t_le` (prop41.py).** Para r > 2000 e
   t > 8, devolve None (superestimativa segura); para t ≥ 3 o
   limite do scan escala com 1/(t·bitlen(r)) (~20 ms por
   chamada). Para t ≤ 2 o scan completo é mantido (exato).
8. **Cache de fatoração (nucleo.py).** `fatorar` com LRU
   (8192 entradas, determinístico): as peças ciclotômicas dos
   primos fixos são refatoradas uma única vez em vez de uma vez
   por filho da listagem.
9. **Trial division e rho por tamanho (nucleo.py) — REVERTIDO.**
   A versão com trial division até 1000 e rho pulado para resto
   > 10¹² foi revertida em 2026-12-01: ela mudava os resultados
   do fecho (fatores em (1000, 10⁵] viravam cofatores), o que
   mudava a forma do DFS s=2 e deixava o lado (a) 4x mais lento
   (86,7 s → > 300 s). Com o revert, o lado (a) fecha em 3,5 s
   (as outras otimizações continuam valendo). O corte que ficou
   é só o de resto > 10⁵⁰ (rho não quebra resto > 10⁵⁰ no
   orçamento de qualquer forma). `_potencia_prima` só com k
   primos + recursão (0 divergências em 289 casos contra a
   versão antiga).
10. **Cache de intervalo em `m_t_le` (prop41.py).** m_t ≤ L é
    monótono em L: guarda [L_true_max, L_false_min] por (r, t)
    e reutiliza entre filhos (os L diferem em ~10⁻⁸).
11. **`primos_de_numero` com fatoração completa (nucleo.py).**
    `fatorar(completo=True)` desliga os cortes de performance;
    se restar cofator, levanta erro — nunca devolve composto
    como primo. (Antes, devolvia o cofator como "primo" e omitia
    os primos reais: perdeu os plantados B e C, s=3/s=4 com
    unknowns > 10⁶ — 8887 e 172849 escondidos num cofator de
    31 dígitos. Com o fix, B e C são encontrados.)

## Resultados (2026-12-01)

- **Lado (a) do nó residual: FECHADO.** 0 amigos, 0 recusas,
  **3,5 s** (era 86,7 s antes das otimizações). Contagens
  completas: nos 64, mortos_R1 0, mortos_sup 4, mortos_55i 4,
  mortos_hi 0, mortos_fecho 40, pins 10, cofatores 0, splits 0,
  aprofundamentos 7, ramos_exatos_aprof 54, regioes 0,
  s1_resolvidos 1, s2_nos 6, s2_por_fecho 0,
  s2_por_enumeracao 0, s2_enumerados 0.
- **Lado (b) do nó residual (a banda): NÃO FECHADO.**
  Gargalo: a listagem saturada. O teste inteiro deixa passar
  ~9,9% dos primos da banda (cauda r=13, a=32) — ~554 mil
  filhos s=2 — e cada filho custa ~0,11 s (quente; o primeiro,
  frio, 1,6 s): ~17 h em 1 núcleo. Os filhos exatos do passo
  de região estão rápidos (nó 13⁴⁰/7¹³⁰: 21,3 s). Ver o
  relatório da Etapa 1.
- **Família (lado a): 0 amigos, mas 1 RECUSA cada** — "5.5(i)
  não disparou após aprofundar", deixando de 387 mil a 4,17 mi
  de primos sem cobrir (lo, hi]. Não fechada. O residual fecha
  com 0 recusas; a família não.
- **Amigos plantados (`testes/test_plantados.py`): TODOS
  ENCONTRADOS** (A s=3 pequenos, B s=3 grandes, C s=4 grandes;
  8,7 s). Amigos genuínos 9/5 são inviáveis de plantar (busca
  exaustiva: 0 com ≤12 primos, expoentes ≤8 — 815.224 nós);
  os casos usam alvos sintéticos. Nenhum amigo perdido.
- **Testes de mutação (`testes/MUTACOES.md`):** 5 mutações;
  M1 e M2 detectadas; M3 fechada pelo fix 5; M4 e M5 não
  detectadas (maquinaria da banda sem cobertura na suíte).
- **Suíte: 5/5 OK** (30,0 s): test_nucleo, test_fecho,
  test_cert, test_prop41, test_plantados.

## Limitação conhecida

`passo_regiao` recusa quando um nó s≥3 não tem primos livres.
Para alvo 9/5 isso é inalcançável no nó residual: todo expoente
fixado (7³², 11²⁶, 13²⁴, 97¹⁴) produz um pin ≤ lo e mata o filho,
e 31¹⁸ / 52361⁶ pinam e baixam s para ≤ 2. Para alvos sintéticos
(amigos plantados) pode aparecer — ver o relatório da Etapa 1.
