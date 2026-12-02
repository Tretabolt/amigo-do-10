# Investigação da recusa da família — Etapa 1 (Fifka)

**Data:** 2026-12-01 (noite). **Status:** mecanismo encontrado e corrigido; família em re-execução.
**Código:** `~/workspace/fifka-reproducao/etapa1/` (`cert.py` corrigido; teste de regressão em `testes/test_cert.py`, teste 8).
**Re-execução da família:** rodando em segundo plano (pid 7763, log `/tmp/familia_a_fix.log`).

## Resumo em uma frase

Não é um problema matemático e não é um erro de constante: é um **defeito de roteamento** — o `filho_c` da família caía num ramo do código que só sabia recusar, quando a rota correta (a maquinaria de banda, que já existia e funciona) estava a uma condição de distância. O fix manda o nó para a banda quando 5.5(i) **nunca** pode disparar. O lado (a) verdadeiro da família sempre fechou; a recusa era do `filho_c`, não do lado (a).

## 1. O que recusava, exatamente

O nó residual `C = [5, 7, 11, 13, 31, 97, 52361]`, `s = 3`, fecha o lado (a) com 0 amigos e 0 recusas. A família — mesmo `C` com o sétimo primo trocado (52363, 52369, 52379, 52387, 52391) e o nó seguinte `{5, 7, 11, 13, 31, 97, 52433}` — rodava rápido (0,7–3,7 s cada), 0 amigos, mas **1 recusa cada**: "5.5(i) não disparou após aprofundar", deixando 387 mil a 4,17 milhões de primos sem cobertura.

A instrumentação mostrou que o nó que recusa **não é o lado (a)**. O `_trata_s3` divide o nó em três filhos (split): (a) `hi = B−1`, (b) `U₁ = B` se primo, (c) `lo = B` com o `hi` herdado. O que recusa é o **filho_c**: `lo = B_próprio`, `hi = 102507527` (o `B−1` do residual, herdado). O filho_a fecha sozinho, com 0 recusas:

| nó | filho_a standalone | recusa |
|---|---|---|
| 52363 | 4,9 s, 0 amigos, 0 recusas, 63 nós, 3 mortos por 5.5(i) | filho_c |
| 52433 | 0,5 s, 0 amigos, 0 recusas, 59 nós, 3 mortos por 5.5(i) | filho_c |

(A mensagem de recusa dizia "lado (a)" — rótulo errado; o fix corrige a mensagem.)

## 2. O mecanismo, com números

O filho_c tem `lo = B_próprio` e `hi = 102507527` (herdado do residual). O `B_próprio` da família é **menor** que o do residual (52363 → `B = 95375723`; 52433 → `B = 27792334`; residual → `B = 102507528`). Por isso o `hi` herdado é **maior** que o `B_próprio`, e o intervalo `(B_próprio, 102507527]` é largo — 387 mil primos (52363) a 4,17 milhões (52433) — e 5.5(i) não consegue fechá-lo.

A condição de disparo de 5.5(i) é `p_min · I(hi²) > 9/5`. Depois do aprofundamento, `p_min` chega a `p_sup` (o aprofundamento funciona: gap de 3,95e-28 para 52363 e 5,44e-26 para 52433). Mas mesmo com `p_min = p_sup`, o produto fica **abaixo** de 9/5 — por uma margem minúscula:

| nó | déficit em `p_sup·I(hi²) − 9/5` (hi herdado) | margem com o `B` próprio |
|---|---|---|
| 52363 | −1,31e-09 | +3,15e-16 |
| 52369 | (negativa, mesma ordem) | +4,66e-16 |
| 52379 | (negativa, mesma ordem) | +8,17e-16 |
| 52387 | (negativa, mesma ordem) | +7,07e-16 |
| 52391 | (negativa, mesma ordem) | +1,00e-15 |
| 52433 | −4,72e-08 | +3,64e-15 |
| 52361 (residual) | — (fecha) | +2,18e-16 |

Leitura: com o **próprio** `B` de cada nó, a margem é positiva (embora minúscula, ~1e-16) — o lado (a) fecha. Com o `hi` **herdado** (maior que o `B` próprio), a margem vira negativa: `I(hi²)` é menor quando `hi` é maior, e o produto cai abaixo de 9/5. Como `p_min ≤ p_sup` sempre (com desigualdade estrita havendo primos livres), **nenhum** aprofundamento pode fazer 5.5(i) disparar ali. O código antigo, nesse ponto, só tinha duas saídas: enumerar (se o intervalo tivesse ≤ 2000 primos) ou recusar. O intervalo tem 387 mil a 4,17 milhões de primos — então recusava. Sempre. Por construção.

Isto **não** é um defeito do Lema 5.5(i) e **não** é um erro de constante no aprofundamento: o aprofundamento está correto (chega a `p_min = p_sup`), e 5.5(i) está correto (genuinamente não se aplica a esse intervalo). É um terceiro caso que o código não previa: um nó de banda (`lo ≥ B−1`) com `hi` setado em que 5.5(i) nunca dispara. A rota correta para um nó de banda é a maquinaria de banda (passo de região + listagem saturada) — que é exatamente o que o nó sem `hi` já faz. O ramo com `hi` simplesmente não tinha essa saída.

## 3. O fix (em `cert.py`)

Duas mudanças, mais a correção do rótulo da mensagem:

**a) Rota de banda quando 5.5(i) nunca pode disparar** — novo predicado `_banda_sem_55i(no)`, usado em `ao_deep` (o ramo com `hi` de `_trata_s3`):

```python
def _banda_sem_55i(no):
    hi = _hi_efetivo(no)
    if hi is None: return False
    B = no.B_min()
    if B is None: return False
    if no.lo < B - 1: return False
    if not no.livres(): return False
    return no.p_sup() * I_B2(hi) <= no.alvo
```

Se verdadeiro, `ao_deep` chama `passo_regiao(nd, est)` em vez de recusar. A condição é segura: `p_min ≤ p_sup` sempre, e `p_min < p_sup` havendo primos livres (pois `I(p^a) < sup(p)`), logo `p_min·I(hi²) < alvo` sempre — 5.5(i) não pode disparar nem com aprofundamento perfeito. (O caso de igualdade exata com `s ≥ 2` exigiria `p_min = p_sup`, impossível com primos livres; e sem primos livres o predicado retorna `False`.) O resto do comportamento não muda: se 5.5(i) **pode** disparar, o caminho antigo (enumerar se curto, recusar se longo) continua valendo — o fix não mascara nenhum problema de aprofundamento.

**b) Cap da listagem em `min(h, hi)`** — em `listagem_saturada`, a listagem cobria `U₁ ∈ (lo, h]` pela restrição de saturação, sem respeitar o `hi` herdado. Agora lista `(lo, min(h, hi)]` (pré-skip e enumeração de primos usam o cap). Sem o cap, um nó de banda com `hi` setado listaria primos além do `hi` do pai — trabalho a mais, e filhos com `q > hi` que não pertencem ao nó. (Para o residual, `hi` é `None` e o cap é inócuo.)

**c)** A mensagem de recusa perdeu o prefixo errado "lado (a):" — agora é "5.5(i) não disparou após aprofundar; N primos em (lo, topo]".

## 4. Evidência de que o fix está certo

**Reprodução da recusa (pré-fix).** Nó truncado `(lo=B, hi=B+100000)` para 52363 e 52433 — mesmo `lo`/`hi` relativos do filho_c, num intervalo menor. No código pré-fix, ambos recusam ("5.5(i) não disparou após aprofundar; 5522 primos" / "5791 primos"). É o teste 8a: falha no código pré-fix, passa no pós-fix.

**Rota de banda é barata na listagem.** No intervalo do filho_c, o teste inteiro do Lema 6.7 mata quase tudo:

| nó | primos no intervalo | mortos | sobreviventes | projeção dos filhos s=2 |
|---|---|---|---|---|
| 52363 | 387 485 | 386 419 (99,72%) | 1 066 | ~2 min (1 núcleo) |
| 52433 | 1 585 653 | 1 585 033 (99,96%) | 620 | ~1,1 min (1 núcleo) |

O perfil de morte cresce com `q`: ~0% em `(B, B+3000]`, ~81% em `(B+3000, B+100000]`, 100% além de `B+100000`. A listagem em si custa segundos; o custo real da rota de banda é o **passo de região** (ver §6).

**Teste de regressão (teste 8, `testes/test_cert.py`) — passa.** 8a: o nó truncado `(lo=B, hi=B+100000)` roteia para o passo de região (chamado 1x), 0 amigos, 0 recusas. 8b: validação cruzada da listagem real contra a enumeração direta no nó truncado `(lo=B, hi=B+3000)`: a listagem lista exatamente os 160 primos de `(B, B+3000]` (o cap funciona — sem ele, `h ~ 1,9e8` listaria milhões), 160 sobreviventes, 0 amigos; a enumeração direta resolve os mesmos 160 primos e encontra os mesmos 0 amigos; 0 recusas nos dois lados.

Detalhe honesto do teste 8b: a primeira versão falhou numa guarda minha (eu esperava que o caminho antigo passasse por `ao_deep`, mas com o limite levantado ele enumera pelo atalho de intervalo curto de `_trata_s3`). A comparação de amigos estava certa; só a guarda estava errada. Corrigida: a guarda agora é `nos ≥ 100` (prova que a enumeração resolveu os primos de fato).

**Suíte completa: 5/5 OK** (`run_all.py`, 69,1 s) — `test_cert` 35,8 s, `test_fecho`, `test_nucleo`, `test_plantados` (todos os plantados encontrados), `test_prop41`. Nenhuma regressão.

**Primeira versão do teste estourou 15 min** presa no passo de região real (filhos exatos com fecho sobre `σ(p^a)` grande). Por isso o teste 8a usa stub no passo de região (verifica o roteamento) e o 8b captura a cauda sem rodar os filhos exatos (verifica a listagem). O fechamento real da família é verificado pela re-execução (§5), não pela suíte.

## 5. A família agora fecha? (re-execução em andamento)

`rodar_familia_a.py` (os 6 membros, lado (a)) foi relançado com o fix em **2026-12-01 às 19:57** (pid 7763, log `/tmp/familia_a_fix.log`). Até o fechamento deste relatório, **nenhum nó terminou ainda** — o primeiro nó (52363) está no passo de região do filho_c. Não é um travamento: é o custo esperado (§6). O resultado final (0 recusas esperado) será conferido no log; se algum nó recusar ou achar um amigo, o relatório será atualizado — **não declaro a família fechada antes de ler o log**.

Projeção por nó: filho_a rápido (0,5–4,9 s) + filho_c: listagem ~1–2 min + passo de região (dezenas de minutos, ver §6). Estimativa total para os 6 nós: **1–3 horas**.

## 6. O custo real: o passo de região (não a recusa)

O fix troca uma recusa instantânea por um cálculo real — e esse cálculo é caro. O passo de região enumera filhos exatos `a_r ∈ [m(r), A]` (A = teto da Prop. 4.1, ~150–190 aqui) e cada filho faz fecho sobre `σ(p^a)` com `a` grande; alguns filhos custam centenas de segundos (a corrida do lado (b) registrou um filho de **537 s**). É o mesmo gargalo que a corrida do lado (b) do residual está moendo há mais de 1h. Isto não é um problema introduzido pelo fix — é o custo inerente da maquinaria de banda, que o lado (b) já pagava. Mas é o custo que agora determina o tempo da família e da Etapa 2.

## 7. Impacto no lado (b) e na Etapa 2

**Lado (b) do residual: nenhum impacto.** (i) A corrida em andamento (pid 1787, log `/tmp/lado_b5.log`, 1h24m) carregou o `cert.py` antigo na memória antes da edição — a edição não a afeta em nada, e ela **não foi tocada** (não foi morta, reiniciada, nem teve seus arquivos alterados). (ii) Mesmo que fosse recarregado, o fix seria inócuo ali: o lado (b) tem `hi = None`, e `_banda_sem_55i` retorna `False` sem `hi`; o cap da listagem é inócuo sem `hi`. Provado pelo código, não por sorte.

**Etapa 2 (censo): o mecanismo não a ameaça.** A recusa era um defeito de roteamento num caso específico (nó de banda com `hi` herdado), não uma lacuna matemática — nada precisa ser provado a mais por causa dela. O censo usará o roteamento corrigido: qualquer nó de banda com `hi` em que 5.5(i) nunca dispara vai para a banda em vez de recusar. Dois riscos **pré-existentes e independentes** continuam abertos para a Etapa 2 (não são consequência desta investigação): (a) o teto `omega_r` (`max(40, 2+log_r(L))`) não é um teto provado — a Etapa 0 mostrou `omega_r(7, 6.6·10⁴⁹) = 63 > 2+log₇ ≈ 60`; (b) o custo do passo de região (§6) é o gargalo computacional do censo, não a recusa.

## 8. O que falta

1. **Ler o log da re-execução da família** (`/tmp/familia_a_fix.log`, pid 7763) quando terminar e confirmar 0 recusas / 0 amigos nos 6 nós. Se houver recusa ou amigo, investigar — não assumir.
2. **Lado (b) do residual** continua moendo (pid 1787); sem novidade até ele terminar ou o lado (b) da família ser tentado.
3. **Etapa 2:** decidir o teto `omega_r` provado e orçar o custo do passo de região no censo — o gargalo agora é computacional, não de roteamento.
