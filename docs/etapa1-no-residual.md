# Etapa 1 — o nó residual (reprodução de Fifka) — relatório

**Data:** 2026-12-01
**Código:** `~/workspace/fifka-reproducao/etapa1/` (implementação própria, Python; nada de código de Fifka, nada modificado em `~/workspace/solitary10`, nenhum push no GitHub)
**Veredicto: Etapa 1 PARCIALMENTE COMPLETA — o lado (a) do nó residual está fechado; o lado (b) (a banda) NÃO está fechado.** O bloqueio é performance, não correção: a listagem saturada precisa de ~17 h em 1 núcleo e não cabe numa sessão. Os amigos plantados, que chegaram a bloquear a etapa, foram encontrados depois de um fix real. A família (lado a) tem 0 amigos mas 1 recusa cada — também não fechada.

## O nó residual, em linguagem simples

O solitary10 parou num nó: C = [5, 7, 11, 13, 31, 97, 52361], com 3 primos desconhecidos e o 5 fixado no expoente 2. O split do Bloco 7 (B = 102.507.528) divide o problema em dois lados:

- **Lado (a):** o primeiro desconhecido U₁ ≤ B−1. **FECHADO.**
- **Lado (b):** o primeiro desconhecido U₁ > B (a "banda", de 102.507.528 a 615.045.164 — ~26 milhões de primos). **NÃO FECHADO.**

Fechar um lado significa: 0 amigos (nenhum número com σ(N)/N = 9/5) e 0 recusas (o certificador conseguiu decidir todos os nós, sem deixar nenhum sem resposta).

## 1. O que foi implementado

A maquinaria da banda, ativa só em nós da banda com s ≥ 3 (`cert.py`, `prop41.py`, `fecho.py`, `nucleo.py`):

- **Lower lift** (`lower_lift`): levanta o piso de um primo; quando o doubling passa de 10¹² (nó quase-justo), devolve 10¹² em vez de levantar erro (lift válido e mais fraco).
- **Aprofundamento** (`aprofundar`): com τ = 1/(nf·T³), como provado na Etapa 0.
- **Dicotomia da saturação** (Lema 6.3): caso saturado vs não-saturado.
- **Passo de região** (Regra 6.5): enumera o expoente de um primo até o teto da Prop. 4.1; a cauda (expoente acima do teto) vai para a listagem.
- **Listagem saturada** com o teste inteiro (Lema 6.7 + Regra 6.6(ii)): para cada primo q da banda, o teste inteiro decide se ele pode ser o próximo desconhecido; os sobreviventes viram filhos s=2.
- **As duas correções da Etapa 0, como código:** (a) Lema 5.5(ii) — quando todos os desconhecidos estão fixos, descarta κ e roda a busca exata R2, nunca mata por essa frase (o fix estava incompleto: `_kill_hi` matava o nó s=0 antes de R2 rodar; corrigido — teste 7 em `test_cert.py`); (b) teste forte D1 — nunca o teste literal de teto do §10, que é falso em N arbitrário.

## 2. Lado (a) — FECHADO

```
== lado (a): U_1 <= B-1 (3,5 s) ==
   no: C=[5, 7, 11, 13, 31, 97, 52361], s=3, fixos={5: 2}, lo=52361, hi=102507527
   nos: 64
   mortos_R1: 0
   mortos_sup: 4
   mortos_55i: 4
   mortos_hi: 0
   mortos_fecho: 40
   pins: 10
   cofatores: 0
   splits: 0
   aprofundamentos: 7
   ramos_exatos_aprof: 54
   regioes: 0
   s1_resolvidos: 1
   s2_nos: 6
   s2_por_fecho: 0
   s2_por_enumeracao: 0
   s2_enumerados: 0
   amigos: []
   recusas: []
```

**0 amigos, 0 recusas, 3,5 s.** (Era 86,7 s antes das otimizações desta sessão; as contagens são as mesmas.) As 4 mortes por `sup` e as 4 por 5.5(i) são os kills esperados do aprofundamento; os 40 mortos por fecho são os filhos cujos pins caem ≤ lo.

## 3. Lado (b) — NÃO FECHADO (bloqueio de performance)

O lado (b) tem duas partes:

- **Filhos exatos do passo de região:** rápidos. Os mais lentos medidos: nó 13⁴⁰/7¹³⁰ (21,3 s) e 13⁴⁰/7¹⁴⁸ (23,1 s). O gargalo original aqui era `n_order(q, r)` do sympy, que fatora r−1 — para r ~ 10¹³⁰ travava (425,7 s num único teto). Fix: `ordem_impar(q, r)` — ord_r(q) é ímpar ⟺ q^m ≡ 1 (mod r), m = parte ímpar de r−1 — uma única potência modular (diferencial contra `n_order`: 0 divergências, r < 500).
- **A listagem saturada (a cauda): o bloqueio.** Medido na cauda real (passo de região escolhe r=13, A=31; cauda 13³²):
  - Primos na banda (102.507.528, 205.015.056]: ~5,6 milhões.
  - O teste inteiro deixa passar **9,89%** — **~554 mil filhos s=2**.
  - Cada filho custa **~0,11 s** (quente; o primeiro, frio, 1,6 s) — o custo é quase todo scans de `omega_r` para o primo novo q em `_tentar_um_fixo` (folhas do DFS s=2).
  - **Projeção: ~17 h em 1 núcleo** (~4–5 h em 4 núcleos, se paralelizado). Não cabe numa sessão.

  O teste `sup` não ajuda: p_sup × sup(lo+1)² fica logo acima do alvo (1,80000002 > 1,8), por um fio. O teste R1 também não: p_min do filho fica a ~10⁻⁸ do alvo.

  **Estado:** uma corrida do lado (b) com o código atual está rodando em segundo plano (log `/tmp/lado_b5.log`, pid 1787, iniciado 2026-12-01 ~21:30). Ela vai moer os filhos do passo de região e depois a listagem. Não vai terminar nesta sessão.

## 4. Família (lado a) — 0 amigos, 1 RECUSA cada

| 7º primo | tempo | amigos | recusas | nos | mortos_sup | mortos_55i | mortos_fecho | pins | s2_nos |
|---|---|---|---|---|---|---|---|---|---|
| 52363 | 3,7 s | 0 | 1 | 124 | 16 | 3 | 78 | 14 | 11 |
| 52369 | 0,7 s | 0 | 1 | 125 | 15 | 3 | 79 | 14 | 12 |
| 52379 | 1,0 s | 0 | 1 | 127 | 15 | 4 | 76 | 17 | 13 |
| 52387 | 1,0 s | 0 | 1 | 124 | 14 | 3 | 80 | 14 | 11 |
| 52391 | 1,2 s | 0 | 1 | 125 | 15 | 4 | 75 | 18 | 12 |
| 52433 | 1,3 s | 0 | 1 | 116 | 13 | 3 | 73 | 14 | 11 |

A recusa, igual nas seis: **"5.5(i) não disparou após aprofundar"**, deixando de 387 mil (52363) a 4,17 milhões (52433) de primos em (lo, hi] sem cobrir. Ou seja: para esses 7ºs primos, o aprofundamento não produz um nó onde o Lema 5.5(i) dispara — o certificador não consegue fechar, e recusa (não é amigo, é "não sei"). O nó residual (52361) fecha com 0 recusas; a família não. **A família (lado a) NÃO está fechada.** O lado (b) da família nem foi tentado (mesmo bloqueio do residual).

## 5. Amigos plantados — TODOS ENCONTRADOS (bloqueio resolvido)

**O subagente de plantados concluiu "Etapa 1 BLOQUEADA — 2 amigos plantados perdidos". Esse veredicto foi REVERTIDO por um fix nesta sessão.**

- **Amigos genuínos 9/5 são inviáveis de plantar:** busca exaustiva (validada num alvo sintético) achou **0** amigos 9/5 com expoentes pares, ≤12 primos, expoentes ≤8 (815.224 nós, 69,3 s, completo). Não existe amigo genuíno para plantar nesse alcance. Os casos usam alvos **sintéticos** (τ = σ(N)/N por construção), como os plantios s=0/1/2 de `test_cert.py`.
- **Casos** (`testes/test_plantados.py`, 8,7 s):
  - A (s=3, unknowns ~500, hi=600): **ENCONTRADO** (71 nós, 13,7 s).
  - B (s=3, unknowns > 10⁶, hi estreito): **ENCONTRADO** (7 nós, 0,9 s).
  - C (s=4, unknowns > 10⁶): **ENCONTRADO** (12 nós, 0,7 s).
- **Causa raiz da perda (B e C):** `primos_de_numero()` devolvia o **cofator composto** de num(τ) como se fosse primo e omitia 8887 e 172849 (que dividem σ(1000003²) = 3·7·31·8887·172849 e portanto dividem num(τ)). O fecho os classificava como pins; o DFS podava o vetor a=2 (pins ≤ lo) e o amigo se perdia. A causa era uma otimização de performance em `fatorar()` (trial division até 1000 e skip de rho para resto > 10¹²) que deixava a fatoração de num(τ) incompleta.
- **Fix:** `primos_de_numero()` agora usa `fatorar(completo=True)` (orçamento total) e **levanta erro se restar cofator** — nunca devolve composto como primo. Para o alvo genuíno 9/5 (num=9) o defeito não ocorria; o fix o elimina também para alvos sintéticos. Verificado: `primos_de_numero(4796857523494265165888323259704727577627)` = [3, 19, 31, 79, 2179, 8887, 28411, 172849, 5809627, 11733331] (completo, com 8887 e 172849).
- **Nenhum amigo plantado perdido. Critério de bloqueio: NÃO acionado.**

## 6. Testes de mutação

Resumo em `testes/MUTACOES.md` (subagente; 5 mutações, 1 sonda extra):

| Mutação | Resultado |
|---|---|
| M1 — H(q) piso−1 | **DETECTADA** (test_nucleo, 3077 divergências) |
| M2 — teto literal do §10 | **DETECTADA** (test_prop41, teto violado 1165× em 1175; test_cert também perde o amigo do teste 5.5(ii)) |
| M3 — reverter a correção do Lema 5.5(ii) | **FURO — FECHADO depois** pelo fix de `_kill_hi` com s=0 (teste 7 em `test_cert.py`; revertendo o fix, o teste falha com 2 FALHAS) |
| M4 — τ = 1/(nf·T²) | **NÃO detectada** (`aprofundar` nunca é chamado pela suíte; pela Etapa 0 §6.2(c), τ maior é só perda de eficácia, não de correção) |
| M5 — inverter a desigualdade do teste inteiro | **NÃO detectada** (a listagem saturada nunca roda na suíte; a igualdade exata nunca ocorre nas amostras) |

Causa comum dos furos: a maquinaria da banda (`aprofundar`/`passo_regiao`/`listagem_saturada`) e a busca R2 têm 0 chamadas na suíte.

## 7. Otimizações desta sessão (todas com teste)

1. `omega_r`/`w_r`: saída antecipada, potências modulares, cap 1000.
2. Pollard rho 20 mil × 3 sementes (era 200 mil × 6); `fatorar` exclui potências de primo do cofator (Def. 6.9).
3. Poda por cofator no DFS s=2 (Regra 6.11 com cheque de gcd).
4. Fallback R ≤ 1 com hi (L₁ = L₂ = hi).
5. `_kill_hi` retorna False para s=0 (correção do Lema 5.5(ii) completa).
6. `lower_lift` devolve 10¹² em vez de levantar `RuntimeError`.
7. `ordem_impar` sem fatorar r−1 (nó 13⁴⁰/7¹³⁰: 425,7 s → 21,3 s).
8. Corte de custo em `m_t_le` (t > 8 para r > 2000; limite escalado por 1/(t·bitlen) para t ≥ 3).
9. Cache LRU de `fatorar` (8192 entradas, determinístico).
10. Cache de intervalo em `m_t_le` (m_t ≤ L é monótono em L).
11. `primos_de_numero` com fatoração completa (fix do bloqueio dos plantados).
12. `_potencia_prima` só com k primos + recursão (0 divergências em 289 casos).

**Regressão encontrada e revertida:** os cortes de trial division (até 1000 para n > 10¹²) e de rho (skip para resto > 10¹²) **mudavam os resultados do fecho** (fatores em (1000, 10⁵] viravam cofatores), o que mudava a forma do DFS s=2 e deixava o lado (a) 4× mais lento (86,7 s → > 300 s). Revertidos. Com o revert, o lado (a) fecha em **3,5 s** — 25× mais rápido que o original, porque as outras otimizações continuam valendo.

## 8. Suíte

**5/5 OK (30,0 s):** test_nucleo (2,4 s), test_fecho (0,4 s), test_cert (6,7 s), test_prop41 (11,2 s), test_plantados (9,3 s — todos encontrados em 8,7 s).

## 9. Notas para a Etapa 2

1. **O bloqueio da Etapa 1 é a listagem saturada (~17 h em 1 núcleo).** Para fechar o lado (b), as opções são: (a) paralelizar a listagem (4 núcleos → ~4–5 h); (b) baratear o filho s=2 — o custo é quase todo scans de `omega_r` para o primo novo q em `_tentar_um_fixo`; um teto mais barato para o expoente de q (ou cache de `teto_expoente` por (r, L1, L2) com tolerância) cortaria o grosso; (c) fortalecer o teste inteiro para baixar os ~9,9% de sobrevivência (o teste `sup` falha por um fio: 1,80000002 > 1,8).
2. **A recusa da família (5.5(i) não dispara após aprofundar)** é um segundo problema, independente: o aprofundamento não produz o disparo do Lema 5.5(i) para os 7ºs primos 52363–52433. Investigar por que o disparo depende do 7º primo — e se há um aprofundamento mais forte (ou um split) que o produza.
3. **Risco registrado (não investigado):** a superestimativa de `omega_r` quando o scan é indeterminado — `max(40, 2+log_r(L))` — **não é um teto provado**. A Etapa 0 mostrou omega_r(7, 6,6·10⁴⁹) = 63 > 2+log₇(6,6·10⁴⁹) ≈ 60. Para r pequeno o scan é sempre exato (nunca cai nesse ramo); para r grande, o ramo é atingido e o teto pode ficar **abaixo** do valor verdadeiro — o que, no DFS s=2 (onde o teto limita os expoentes enumerados), poderia perder um amigo. Os plantados passam, mas a prova de que esse ramo é seguro para r grande **não existe**. Antes de usar a Etapa 1 como base para ω ≥ 11, esse ramo precisa de uma prova ou de um teto provado (ex.: scan exato com orçamento maior, ou teto via m_t computado exatamente para os (r, t) relevantes).
4. **M4 e M5 (mutações não detectadas):** a suíte precisa de cobertura da banda — um teste que rode `aprofundar` e `listagem_saturada` num nó sintético pequeno, e um teste do `omega_r` com τ alterado.
5. **O lado (b) está rodando** (log `/tmp/lado_b5.log`, pid 1787). Se terminar, as contagens (q_listados, q_mortos_teste, q_sobrevivem, amigos, recusas) completam este relatório. Se for interrompido, recomeça do zero (o cálculo é determinístico; não há checkpoint).

## 10. Fechamento — Etapa 1 completa (2026-12-04 01:19 -03)

**Resultado: critério de saída atendido.** O nó residual e a família fecharam com zero amigos e zero recusas. Etiqueta: VERIFIED-NUMERICALLY (corridas completas, aritmética exata; escopo: estes nós — não é uma prova de ω ≥ 11).

### Lado (b) — fechado 2026-12-03 18:42 -03

- `lado (b) TOTAL 6516.8s` — 71.838 nós, amigos `[]`, recusas `0`.
- Checkpoint: 1.376 unidades em `lado-b-2026-12-02-reinicio.checkpoint.jsonl`.
- Contagens: mortos_sup 12, mortos_55i 0, mortos_hi 20.241, mortos_fecho 28.728, pins 99, cofatores 120.752, splits 0, aprofundamentos 45, ramos_exatos_aprof 54, regiões 39.

### Família — fechada 2026-12-04 01:19 -03

- `familia lado (a): fim (7307.7s)` — 364.962 nós, amigos `[]`, recusas `0`. Checkpoint 6/6.
- Totais: mortos_R1 0, mortos_sup 88, mortos_55i 20, mortos_hi 147.833, mortos_fecho 156.058.

| Nó (7º primo) | Tempo | Nós | Amigos | Recusas |
|---|---|---|---|---|
| 52363 | — * | 70.544 | [] | [] |
| 52369 | 6.260,7 s | 66.907 | [] | [] |
| 52379 | 5.292,3 s | 61.680 | [] | [] |
| 52387 | 5.735,9 s | 59.953 | [] | [] |
| 52391 | 6.200,5 s | 70.291 | [] | [] |
| 52433 | 1.107,0 s | 35.587 | [] | [] |

* 52363 fechou no segmento das 11:04 de 03/12; o tempo dele está no log anterior — este log só guarda o acumulado (70.544 nós ao iniciar 52369).

### O que destravou o fechamento (depois da §9)

1. **Teto de omega_r provado** — o risco da §9.3 foi fechado: teto provado U = Φ(r)·(⌊log_r(L+1)⌋+1) + valores exatos por Hensel lifting (casos de crash: 1010 no lado (b), 1011 na família). A alegação antiga omega_r(7, 6,6·10⁴⁹) = 63 estava errada; o valor verdadeiro é 59.
2. **Break invertido** — `_resolver_U_por_alvo` em cert.py: `if v < alvo: break` → `if v > alvo: break` (commit 7143b88c). Sem o fix, amigos com expoente > 2 no primo resolvido seriam perdidos.
3. **Recusa da família (§9.2) resolvida como bug de roteamento, não lacuna matemática** — o nó recusante era o filho_c do split, herdando hi = 102507527 do residual; roteado para a maquinaria da banda com o predicado `_banda_sem_55i` e listagem limitada.
4. **Checkpoint + supervisor de reinício automático** — as corridas sobreviveram a 9 reboots da VM em 2 dias; os reboots 7, 8 e 9 foram relançados sozinhos pelo supervisor (setsid + caminho absoluto + PPID 1), sem nada perdido. A M4/M5 da §9.4 foram fechadas pelo Bloco 1 (cobertura de banda na suíte, 9/9).

### O que isto significa

- O desenho da Etapa 1 se sustenta: a maquinaria da banda (aprofundar / passo de região / listagem saturada) fecha os nós, e os plantados continuam todos encontrados (suíte da Etapa 1 6/6 após o fix do break; suíte do Bloco 1 9/9).
- Próximo passo, por decisão do Dan: Etapa 2 (censo) conforme o plano, ou Bloco 2 conforme a §5 de `PHASE_1.md`. Nada avançado sem o ok dele.
