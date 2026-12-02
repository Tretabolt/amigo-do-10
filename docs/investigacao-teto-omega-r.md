# Investigação do teto de omega_r — o que matou o lado (b) e a família, e o conserto

**Data:** 2026-12-02 (investigação iniciada na noite de 2026-12-01)
**Código:** `~/workspace/fifka-reproducao/etapa1/` — `prop41.py` (omega_r), `cert.py` (guardas de alvo, tetos sob demanda)
**Testes:** `~/workspace/fifka-reproducao/etapa1/testes/test_omega_r.py` (novo)

## Resumo em uma frase

O teto de `omega_r` que o código usava (`max(40, 2+log_r(L))`) nunca foi provado — e o método que o calculava por varredura morria quando o expoente passava de 1000. Isso matou **as duas** corridas longas em 2026-12-01: o lado (b) do residual (~20:34) e a re-execução da família (~21:20). O conserto calcula `omega_r` **exatamente** (por levantamento de Hensel) quando é viável e devolve um **teto provado** quando não é — nunca mais uma estimativa. Junto vieram duas proteções que o teto provado tornou necessárias, e uma otimização que devolveu a velocidade. Tudo verificado por testes; o lado (b) e a família podem ser reiniciados, com as ressalvas da seção 7.

## 1. O que é omega_r, e onde ele é usado

`omega_r(r, L)` = o maior `t ≥ 1` tal que `m_t(r) ≤ L`, onde `m_t(r)` é a menor raiz de Teichmüller mod `r^t` — isto é, o menor valor de `y^(r^(t-1)) mod r^t` para `y = 2..r-1`. Em palavras simples: ele mede **quantos primos distintos podem aparecer** nas condições da Prop. 4.1 (o teto de expoente). Ele entra no teto `A` da Prop. 4.1 (`exponent_bound`, `prop41.py:266`): `A += omega_r(r, Li) + lam_u` para cada teto `Li`. Esse `A` limita o expoente do primo `r` em `N` — e o código **enumera** expoentes até `A` (no passo de região, `passo_regiao`, e no passo s=2, `_tentar_par` / `_tentar_um_fixo`). Por isso `A` precisa de duas coisas ao mesmo tempo: ser **≥ o valor verdadeiro** (senão um amigo pode ser perdido — falso negativo) e ser **apertado** (senão a enumeração explode).

O código antigo calculava `omega_r` por varredura (`m_t_le`): testava `t = 2, 3, ...` procurando um `y` com resíduo `≤ L`, com um limite de 50 `y`'s por `t`. Quando a varredura não decidia, devolvia `max(40, 2+log_r(L))` — e quando `t` passava de 1000, **levantava `RuntimeError`**. O `max(40, 2+log_r(L))` era apresentado como "superestimativa segura", mas **nunca foi demonstrado** que fica acima do valor real. A intuição era que `m_t(r) ~ r^(t-1)`, logo `omega_r ~ 1+log_r(L)` — e de fato, nos casos medidos, a estimativa estava acima do valor real. Mas "em geral está acima" não é um teorema, e o projeto recusa antes de mentir: um certificado não pode depender de uma estimativa não provada.

## 2. A causa da morte (reprodução)

Os dois logs terminam no mesmo lugar:

```
File ".../prop41.py", line 156, in omega_r
    raise RuntimeError(f"omega_r sem teto r={r} L={L}")
RuntimeError: omega_r sem teto r=7 L=943267...   (lado (b), L de 853 dígitos)
RuntimeError: omega_r sem teto r=7 L=400308...   (família, L de 855 dígitos)
```

Caminho: `passo_regiao` ← `teto_expoente` ← `exponent_bound` ← `omega_r`, dentro de `aprofundar` ← `_trata_s3`. O `L` é um teto do Lema 6.3 (astronômico, ~10^852). Para ele, `floor_log_7(L+1) = 1009` e o valor verdadeiro é `omega_r(7, L) = 1010` — **acima do cap 1000** do scan. O scan morreu antes de chegar lá (e, sozinho, levaria 30,6 s para calcular 1010; o levantamento faz em 0,23 s).

Verificação direta (código novo, nos dois `L` exatos dos logs):

| caso | `L` (dígitos) | `floor_log_7(L+1)` | `omega_r` exato | estimativa antiga | teto provado Φ |
|---|---|---|---|---|---|
| lado (b) | 853 | 1009 | **1010** (0,23 s) | 1011 | 2020 |
| família | 855 | 1011 | **1011** (0,23 s) | 1013 | 2024 |

Detalhe importante: nos dois casos a estimativa antiga estava **acima** do valor real (1011 > 1010; 1013 > 1011). A estimativa não causou um certificado errado aqui — ela só não é provada, e o scan que a acompanhava é que matou a corrida. O contraexemplo da Etapa 0 continua valendo como advertência: `omega_r(7, 6,6·10^49) = 59` (verificado duas vezes, em processo fresco), enquanto a estimativa dá 60 — e a alegação da Etapa 0 de que valia 63 estava **errada** (o valor exato é 59).

## 3. O conserto (híbrido, sem estimativa)

### 3a. Exato por levantamento (r pequeno / custo baixo)

`a_{t+1} = a_t^r mod r^{t+1}` (levantamento de Hensel das raízes de Teichmüller), começando com `a_1^(y) = y`. Os resíduos são **não-decrescentes em t** (pois `a_{t+1} ≡ a_t (mod r^t)` e `a_{t+1} ∈ [0, r^{t+1})`), logo um `y` com `a_t > L` nunca mais volta — e o primeiro `t` sem sobreviventes é `omega_r`. Custo ~`r · omega_r` pows modulares.

- Diferencial contra o scan ingênuo: **135 casos, 0 divergências**.
- Caso do crash: **1010 em 0,23 s** (o ingênuo levava 30,6 s e morria no cap).
- `r=97, L~10^852`: 430 em 3,6 s. `r=52361, L~10^33`: 8 em 1,6 s (o scan cheio levaria 2,8 s — o levantamento ganha sempre).

### 3b. Teto provado Φ (r grande / custo alto)

`U = Φ(r) · (floor_log_r(L+1) + 1) ≥ omega_r`, onde `Φ(r) = max{φ(d) : d | r-1, d ≥ 2}`.

**Esboço da prova (Lema do teto Φ).** Seja `x = m_t(r)` a menor raiz de Teichmüller mod `r^t`. As raízes são exatamente as raízes de Teichmüller (o mapa `y ↦ y^(r^(t-1))` é bijeção no grupo, pois `mdc(r^(t-1), r-1) = 1`), logo `x` tem ordem `d | r-1` com `d ≥ 2` (não é 1, pois `y ≥ 2`). Então `Φ_d(x) ≡ 0 (mod r^t)` — `x` é raiz primitiva `d`-ésima mod `r^t` — e `Φ_d(x) ≠ 0` como inteiro, logo `Φ_d(x) ≥ r^t`. Como `|Φ_d(x)| ≤ (x+1)^{φ(d)}`, vem `x ≥ r^{t/φ(d)} - 1 ≥ r^{t/Φ} - 1`. Se `m_t(r) ≤ L`, então `r^{t/Φ} ≤ L+1`, logo `t ≤ Φ·log_r(L+1) < U`. ∎

Verificação: **224 checagens (lema + teto), 0 falhas**. Valores de Φ: `Φ(5)=2, Φ(7)=2, Φ(11)=4, Φ(13)=4, Φ(17)=8, Φ(19)=6, Φ(23)=10, Φ(29)=12, Φ(31)=8`. Para `r > 10^6` usa-se o crudo `Φ ≤ r-2` (sem fatorar `r-1`).

O teto é **frouxo**: `U` é ~`Φ` vezes maior que o valor real (~`r/2` vezes para `r` grande). Exemplo: `omega_r(102507541, 10^600) = 7688065425` (U provado) contra estimativa antiga 76 (o valor real é ~76). Essa frouxidão é o preço da prova — e é por isso que o passo s=2 precisou das guardas da seção 4. Não existe teto elementar apertado: provar `m_t(r) ≥ r^{t-c}` exigiria controlar o múltiplo `k` em `Φ_d(x) = k·r^t`, que é tipicamente enorme — fora do alcance elementar.

### 3c. A escolha (orçamento de custo)

`omega_r(r, L)` novo: se o custo estimado do levantamento, `r·(floor_log_r(L+1)+1)`, cabe no orçamento de `5·10^7` pows **e** `r ≤ 2·10^6`, devolve o **exato**; senão, devolve o **teto provado U**. Nunca uma estimativa. Memoizado por `(r, L)`. Se o levantamento passar de `U` (impossível pela prova), levanta erro — é alarme de bug, não fallback.

A sequência `m_t(r)` é **cacheada por r** (`_SEQ`): os resíduos `a_t^(y)` não dependem de `L`, então o levantamento de um dado `r` é pago **uma vez** (até o maior `t` pedido) e serve para todos os `L`. Sem isso, `r~10^6` custava ~35 s **por (r, L)** — e o teste de plantados, com 4 primos ~10^6, passava de 17 min. Com o cache, cada `r~10^6` custa ~35–110 s uma vez e depois é lookup instantâneo. O cache de resíduos é uma lista (memória ~36 bytes por `y`; `r ≤ 2·10^6`).

O orçamento é `5·10^7` (não `10^7`) por um motivo concreto — ver a seção 3d. E o Φ exato (via `factorint`) é usado até `r ≤ 10^8` (antes, até `10^6`), para o teto U ser mais apertado quando ele é devolvido: para `r=1000003`, `Φ=333332` dá `U=3.666.652`, contra `U=11.000.011` com o crudo `r-2`.

### 3d. A regressão que o primeiro conserto causou (e o segundo conserto)

A primeira versão do fix (orçamento `10^7`) **quebrou o caso C do teste de plantados** — e foi o teste que pegou. No nó s=2 `C=(5,7,1000003,1000033)`, `lo=1000033`, `hi=1000100`, o teto `L2` tem 67 dígitos. O custo do levantamento para `r=1000003` é `1,2·10^7` pows — **logo acima** do orçamento de `10^7` — então `omega_r` devolvia `U=12.000.012`, o teto `A` ficava `12.000.018`, e o DFS enumerava expoentes `a=2,4,6,...,12.000.018` para `p=1000003`, chamando `fecho_sigma` a cada passo e fatorando `σ(p^a)` com milhares de dígitos (medido: `a=418..462`, 1–2 s cada). O caso C não terminava em 600 s. O teto U, sozinho, é frouxo demais para o DFS: um `A` de milhões é inviável, e as guardas de alvo da seção 4 não alcançam a enumeração do DFS em si.

Conserto: orçamento `10^7 → 5·10^7`. Agora `omega_r(1000003, 10^66) = 12` (exato, 107 s, uma vez por `r`) e `omega_r(1000033, 10^66) = 12` (100 s); o teto `A` fica ~20 e o caso C passa em 155,6 s. O preço é aceitar levantamentos de até ~2–6 min quando o custo está entre `10^7` e `5·10^7` pows — raro, e sempre uma vez por `r` (cache de sequência). Acima de `5·10^7` pows continua devolvendo U (por exemplo, `r~10^6` com `L~10^852` custaria `1,4·10^8` pows, ~17 min — fora).

## 4. Por que o teto provado sozinho explodiria o passo s=2 — e as guardas

Descoberta central da investigação: **devolver U como drop-in mata o passo s=2**. Em `_tentar_par`, o laço interno não tinha `break` e rodava até `A2`; em `_tentar_um_fixo` papel 1, o laço de `a1` só quebra quando `resto ≤ 1`, o que nunca acontece na janela `sup(q) ≤ alvo < sup(q)²`. Com `A ~ 10^8` (U para `r ~ 10^8`), a enumeração é astronômica. Medido, com a lógica antiga e `A1 = 2,05·10^8`, `A2 = 3,08·10^8`:

- laço duplo: ~`1,58·10^16` iterações; em 20 s fez 3041 iterações (152/s, e caindo) → **~3,3·10^6 anos** para terminar.

As guardas (todas exatas, provadas por `I(p^a)` crescente em `a` e `I(p^a) < sup(p)`):

- `_tentar_par`: se `alvo ≥ sup(U1)·sup(U2)`, retorna (produto `< sup(U1)·sup(U2) ≤ alvo`, sem solução); `break` no laço interno quando `v1·Ipa(U2,a2) > alvo`.
- `_tentar_um_fixo` papel 1: se `alvo ≥ sup(q)²`, pula o papel (produto `< sup(q)²`); `break` no laço interno quando `Ipa(U2,a2) > resto`.
- `_tentar_um_fixo` papel 2: se `alvo ≥ sup(U1)·sup(q)`, pula esse `U1`; `break` no laço interno quando `Ipa(q,a2) > resto`.
- Válvula `LIMITE_EXPOENTE_S2 = 2000`: se um expoente passar de 2000, o nó é **recusado** (reportado, nunca certificado). O teto verdadeiro da Prop. 4.1 é ~dezenas; 2000 é 40× isso. A válvula só existe para a janela rara (`alvo` a menos de `~1/q` de 1), onde o laço não tem break pelo alvo — probabilidade ~10⁻⁸ por chamada.

Com as guardas, o caso sintético "alvo impossível" retorna em **0,00 s** (`_tentar_par`) e **0,16 s** (`_tentar_um_fixo`), com 0 amigos — em vez de travar.

## 5. A otimização que devolveu a velocidade (tetos sob demanda)

O conserto exato tem um custo: o levantamento para `r=52361` leva ~1,5 s por chamada, e `_trata_s2` calculava os tetos de **todos** os primos livres antes do DFS — inclusive o de 52361, em todos os nós s=2, mesmo quando o DFS nunca o alcançava (ele poda quase tudo no primeiro primo, pois `σ(7^a)` quase sempre revela um primo `≤ lo`). Resultado: a fatia `B..B+500` passou de ~0,11 s para **2,1 s por filho s=2** (~19× mais lenta) — o lado (b) inteiro iria para ~13 dias.

Conserto: os tetos em `_trata_s2` passaram a ser calculados **sob demanda** (`teto_de(p)`, com cache por nó) — o valor é o mesmo, só muda quando é calculado. Medido na mesma fatia:

| | tempo | chamadas `omega_r` | teto(52361) | veredito |
|---|---|---|---|---|
| antes (teto eager) | 50,8 s | 336 (288 exatos + 48 U) | 48× | 0 amigos, 0 recusas |
| depois (teto sob demanda) | **2,3 s** | 144 (todos exatos, 0 U) | **0×** | 0 amigos, 0 recusas |

O resumo do certifier é **idêntico** nos dois casos (26 nós, 24 s=2, 1 morto por hi). O custo por filho s=2 voltou a ~0,10 s — a taxa da baseline (0,11 s). O lado (b) inteiro, a essa taxa, fica em ~15 h, comparável às 17 h da baseline.

## 6. Testes

Novo arquivo `testes/test_omega_r.py` (9 seções, todas passam):

1. Os dois `L` do crash: `omega_r(7, L) = 1010` e `1011`; teto provado `= 2020`.
2. Contraexemplo da Etapa 0: `omega_r(7, 6,6·10^49) = 59` (a estimativa antiga dava 60).
3. Diferencial levantamento × scan ingênuo: 81 casos, 0 divergências.
4. Teto Φ: 224 checagens, 0 falhas.
5. `r` grande devolve o teto provado U (nunca a estimativa).
6. `teto_expoente` não levanta no nó do crash (`A = 3047`).
7. Guardas de alvo: `_tentar_par` / `_tentar_um_fixo` com alvo impossível retornam na hora, 0 amigos.
8. Tetos sob demanda: fatia `B..B+500` em 2,3 s, 0 amigos, 0 recusas, teto(52361) chamado 0×.
9. Orçamento (caso C): `omega_r(1000003, 10^66) = 12` (exato, 107 s; `U` provado `= 3.666.652`) — falha no código com orçamento `10^7` (devolvia U) e passa com `5·10^7`.

Cada um dos testes 1, 2, 5, 6 e 9 **falha no código antigo** (erro / valor errado / teto U) e passa no novo. O teste 7 falha no híbrido **sem** as guardas (trava) e passa com elas. O teste 9 é lento (~107 s) de propósito: é o preço da exatidão para `r~10^6`, e guarda o orçamento — se alguém baixar o orçamento, o caso C quebra de novo.

Teste de plantados (`test_plantados.py`): **TODOS ENCONTRADOS em 225,7 s** — A (2,6 s), B (67,5 s), C (155,6 s), 0 recusas. O caso C só passou depois do aumento do orçamento (seção 3d).

Suíte da Etapa 1 (`run_all.py`): **6/6 OK em 360,6 s** (2026-12-02) — `test_cert.py` OK (10,2 s), `test_fecho.py` OK (0,4 s), `test_nucleo.py` OK (2,4 s), `test_omega_r.py` OK (110,5 s), `test_plantados.py` OK (225,1 s), `test_prop41.py` OK (11,9 s). Sem regressões. (O `test_cert.py` caiu de 690 s para 10,2 s com os tetos sob demanda.)

## 7. Verificação nos nós que morreram, e recomendação

- **Nó do lado (b):** `omega_r(7, L_crash) = 1010` em 0,23 s; `teto_expoente` no nó do crash devolve `A = 3047` sem levantar. O caminho que matou a corrida (`passo_regiao` → `teto_expoente` → `omega_r`) está consertado no ponto exato da falha.
- **Nó da família:** `omega_r(7, L_crash) = 1011` em 0,23 s.
- **Fatia do lado (b) com o código corrigido** (`B..B+500`): 2,3 s, 0 amigos, 0 recusas, resumo idêntico ao da baseline.
- **Não reiniciei nenhuma corrida** (o recomeço precisa da decisão do Dan; as duas morreram sem checkpoint e recomeçam do zero).

**Recomendação: sim, o lado (b) e a família podem ser reiniciados com o código corrigido.** O que mudou desde a morte: o crash não pode se repetir no mesmo ponto (o levantamento resolve `r=7` em 0,23 s); o passo s=2 está protegido pelas guardas (o teto U não trava a enumeração); e a velocidade está de volta (~0,10 s por filho s=2). Ressalvas honestas:

- O levantamento para `r=52361` com `L` astronômico (passo de região) é lento no pior caso: `r=52361, L~10^852` não terminou em 900 s sob carga (estimativa ~10–15 min por chamada distinta, com cache). Se o passo de região bater muitas vezes nesse caso, a corrida fica mais lenta — mas não morre nem erra. É o preço da exatidão; a alternativa (estimativa) está fora de questão.
- A válvula `LIMITE_EXPOENTE_S2` pode recusar um nó na janela rara (`alvo` a menos de `~1/q` de 1). Probabilidade estimada ~10⁻⁸ por chamada; se disparar, o nó aparece como **recusa reportada**, nunca como certificado. Até agora, 0 disparos em todas as sondas.
- O lado (b) continua sendo ~15–17 h num núcleo, sem checkpoint: se a máquina cair, recomeça do zero. (Não é parte deste conserto, mas vale lembrar.)

## 8. Achado lateral (não corrigido — fora do escopo)

`_resolver_U_por_alvo` (`cert.py`) tem um `break` invertido: `if v < alvo: break`, quando `Ipa(U,a)` **cresce** com `a` — o correto seria `break` quando `v > alvo`. Verificado: `_resolver_U_por_alvo(Ipa(7,4), 5, 100) = None` (esperado 7) e `_resolver_U_por_alvo(Ipa(11,6), 5, 100) = None` (esperado 11); só `a2 = 2` funciona. Consequência: o papel 1 de `_tentar_um_fixo` **perde amigos cujo primo resolvido tem expoente > 2** (falso negativo). Não corrigi aqui — é outro conserto, com seus próprios testes, e o escopo desta tarefa era `omega_r`. Fica registrado para decisão: corrigir o `break` (uma linha) e re-rodar os plantados.

## 9. O que falta

- [x] Suíte completa limpa: 6/6 OK (360,6 s, 2026-12-02).
- [ ] Decisão do Dan: reiniciar o lado (b) (~15–17 h) e/ou a re-execução da família.
- [x] (Follow-up) Corrigir o `break` de `_resolver_U_por_alvo` e re-rodar os plantados — **FEITO 2026-12-02**: `if v < alvo: break` → `if v > alvo: break` (uma linha, `cert.py`); teste de regressão nº 9 em `testes/test_cert.py` (Ipa(7,4)→7, Ipa(11,6)→11, Ipa(7,2)→7, alvo impossível→None); suíte re-rodada (ver relatório de entrega).
- [ ] (Follow-up) Checkpoint no lado (b), para não perder ~2 h se a máquina cair de novo.
