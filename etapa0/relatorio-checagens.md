# Relatório de checagens — Etapa 0 (reprodução de Fifka, ω(N) ≥ 11)

Data: 2026-12-01. Scripts em `fifka-reproducao/etapa0/checks/` (rodar com
`python3 run_all.py` a partir dessa pasta). Tudo em aritmética exata
(`int`/`Fraction`; `sympy` só para primalidade/fatoração de inteiros
pequenos). As checagens partem dos **enunciados** do artigo
(arXiv:2611.28126 v1, 19 pp.), não das provas. Nada do código do Fifka
foi baixado, lido ou rodado; nada aqui percorre árvore de busca; nada
em `~/workspace/solitary10` foi modificado; nada foi empurrado ao GitHub.

## 0. Convenções e números-âncora

Um amigo N de 10 satisfaz σ(N)/N = 9/5, N ≠ 10; N é ímpar, quadrado
perfeito, 3 ∤ N, menor primo 5. I(n) = σ(n)/n. I(p^a) =
(p^{a+1}−1)/(p^a(p−1)); sup(p) = p/(p−1). Nó = (C, s, ℓ, F, m, M, χ).
R* = (9/5)/∏x_p = n/m em termos mínimos. Saturado: ∏_{i<s} sup(U_i) ≥
R*. H(q) = ⌊ρ/(ρ−1)⌋. Teste inteiro do Lema 6.7:
a(q²+q+1)(H²+H+1) ≥ b·q²·H².

**Alvo generalizado (truque da §10).** Onde o lema fala de amigos de 10
(τ=9/5), a checagem usa N0 arbitrários com τ0=I(N0): o lema vale para
qualquer alvo, e N0 pequenos são enumeráveis. A versão literal (τ=9/5)
é o caso particular. A única exceção é a Prop. 4.1, onde a
generalização exige cuidado (ver §5.1): o teto literal não vale para
τ arbitrário, e o correto é o teto generalizado A_τ.

**Nó residual** (o nó que sobrevive até a banda, verificado exatamente):
C=[5,7,11,13,31,97,52361], s=3, fixos {5:2}:
psup = 63452159381/35251200000 ≈ 1,79999998244;
δ = 619/63452159381 ≈ 9,755e−9; Bmin = B' = 102507528;
T = L1 = 615045164; T_safe = 205015056;
banda (Bmin,T_safe] = 5.443.620 primos; (Bmin,L1] = 26.171.279 primos.

**Prop. 7.1** (números verificados exatamente): σ(1091²) = 1191373
(primo); σ(50038757²) = 2503877252143807 (52 bits) =
1191373 × 2101673659 (primo).

**Níveis de Wieferich m_t(r)** (verificados): r=5 → [2,7,57];
r=7 → [2,18,18,1047,1353,34967,82681];
r=11 → [2,3,124,1963,…]; r=13 → [2,19,239,239,…].
w_7(11)=1, ω_7(11)=1 (justo); w_7(23)=1, ω_7(23)=3;
w_7(67)=2, ω_7(67)=3; w_7(79)=2.

## 1. Checagem por força bruta

### Lema 3.5 (índice) — PASSOU
- (a) 8.000 checagens (4.000 N0 × 2 variantes de pmin), 0 igualdades.
- (b) 3.268.105 checagens, premissa verdadeira em 2.197.569; maior
  razão V1/teto = 0,6835 em ((5,5,5), ρ=39/20).
- Obs. 3.6: 2.000 checagens.

### Lema 5.5 (hi) — (i) PASSOU; (ii) 1ª frase PASSOU; (ii) 2ª frase FALHOU
- (i) 133.848 checagens exaustivas; 576 igualdades pmin·I(h²)=τ,
  **todas com s=1, 0 com s≥2** (ex.: N0=5²·7², h=7); estritas s≥2
  confirmadas: 93.440. Monotonicidade: 20.076 checagens.
- (ii) 1ª frase: 340.272 conjuntos de pins; 66.128 casos em que manter
  κ seria verdade mas sem licença (condição suficiente, não necessária).
- (ii) **2ª frase FALHOU** — a única falha encontrada em toda a Etapa 0.
  Contraexemplo concreto: N0=5²·7², nó C={5}, s=1, κ=h=7, P={7}
  contém todos os desconhecidos → o filho s'=0 **contém** N0, logo não
  é vazio. A frase é falsa como escrita; a leitura defensável é só a
  incompatibilidade das condições. O correto é descartar κ e decidir
  por busca exata (R2), nunca matar o nó por essa frase. O script
  `check_lemma55.py` sai com código 1 de propósito. (Este achado
  coincide com a lacuna localizada no passo de provas da §5.5(ii).)

### Lema 5.6 (s=2) — PASSOU
258 nós, 4.922 pares (U1,U2) com sup(U1)sup(U2)>R; maior razão U1/L1 =
0,4955; maior razão U2/(1+mU1) = 0,9913 (quase justo); menor folga de
ρ2−1 ≥ 1/(mU1) = 0 (o passo do lema do denominador é justo em ao menos
um caso).

### Lema 5.8 (cadeia segura) — PASSOU
4.491 nós (η>0, 1+1/η≤300); 949.797 tuplas; premissa verdadeira em
1.449; maior razão U/(1+1/η) = 0,9379; η(ℓ) estritamente crescente em
27.930 passos; valores do nó residual conferidos (§0).

### Lema 6.3 (tetos L_i) — PASSOU
24.192 instâncias com R*>1, 0 saturadas na enumeração pequena, 24.192
não saturadas, 0 violações U_i>L_i; (6.1) verificada em 52.864 passos;
indução L domina em 52.864 passos; maior razão U_i/L_i = 0,4857.
Instâncias saturadas construídas (U1=101, U2=1009): limiar exato
t* = 1029268; 204 saturadas, 210 não saturadas ao redor; **exatamente
1 virada** de classificação, entre os primos 1029263 e 1029277.

### Lema 6.7 (teste inteiro) — PASSOU
6.000 pares aleatórios + 39.353 exaustivos (q≤100, ρ0=n/m, m<60);
equivalência forma inteira ↔ forma fracionária em todos; H≤q em
6.000/6.000 aleatórios (e 36.132/38.031 exaustivos); mata 3.652/6.000
(aleatório); bordas d=0 (ρ=1) e d=1 verificadas (26 casos); 0
igualdades exatas do teste inteiro em 8.632 pares.

### Lema 6.10 / Regra 6.11 / Lema 6.12 (cofatores) — PASSOU
- Lema 6.10: 220 cofatores de σ(p^a) (p≤200, a∈{2,4,6,8,10}); 20
  compostos não-potência, todos com ≥2 fatores primos distintos,
  todos desconhecidos. 35 cofatores justos reais (ex.: σ(19^10) →
  6471681049901 = 104281×62060021; σ(67⁶) → 91828963717 =
  175897×522061).
- Regra 6.11: 3.000 famílias testadas; disparos verificados
  10.935/10.935; fronteiras (pins+2#F==s) com atribuição exata: 3.000.
  Família inválida exibida: c1=100003×100019, c2=100019×100043
  compartilham 100019 (contagem ingênua 4, necessidade real 3).
- Lema 6.12 (s=4): cofatores de σ(19^10) e σ(41^10), coprimos, 4
  desconhecidos dividem o produto.

## 2. Passo adversarial

### (a) Bordas e desigualdades estritas vs não-estritas — nada quebrou, exceto 5.5(ii)
- 3.5(b): 691.078 casos com premissa verdadeira, 0 igualdades, maior
  razão 0,6835.
- 5.5(i): igualdade pmin·I(h²)=τ exibida, sempre com s=1 (ver §1).
- 5.6: U1=Bmin dá sup(U1) ≥ R (ρ2≤1, cota de U2 some) — o `>` estrito
  é essencial.
- 6.7: 0 igualdades exatas em 8.632 pares.
- 5.5(ii) 2ª frase: quebrada (ver §1).

### (b) Arredondamento de H(q) no Lema 6.7 — o piso é correto; o teto é correto mas mais fraco; piso−1 é incorreto
- Varredura principal (6.000 casos, H>q em 100%, teto≠piso em 100%):
  piso mata 5.201; **teto perde 0 mortes; teto mata caso vivo: 0**.
- Micro-varredura na fronteira (3.000 casos, pmin a 1e−12..1e−3 do
  limiar): **teto perde 802 mortes, teto mata vivo 0; piso−1 mata vivo
  802, piso−1 perde 0**.
- Conclusão: arredondar para cima é correto mas mais fraco (nunca mata
  caso vivo); arredondar para baixo além do piso é incorreto (mata 802
  casos vivos na fronteira). Os "3 mortes perdidas por piso−1" da
  varredura principal são artefato do ramo H≤q (t=q → H−1=q).

### (c) Herança da restrição [h, s−1, R*] na Regra 6.5 — a definição descarta corretamente; herdar seria errado
Nó-pai C={5,7,11}, R*=2700/2387 ≈ 1,13113, T=46, h=16; N0 com
U=(13,17,19) satisfaz a restrição (sup(13)sup(17) ≈ 1,15104 ≥ R*).
Fixar U1=13: herdar a parte-produto exigiria sup(17)sup(19) ≈ 1,12153
≥ R* — **falha** (excluiria N0 incorretamente, por isso a Def. 6.4 a
descarta); herdar o hi exigiria 17 ≤ 16 — **falha** (por isso o Lema
5.5(ii) só mantém o hi se nenhum fixado for ≤ h). Fixar U3=19 (>h): hi
continua valendo e a parte-produto também valeria, mas a regra a
descarta por conservadorismo (descartar é sempre correto).
Prop. 7.1: a ordem q1,p3 com orçamento <52 bits mata nó que precisa de
exatamente 2 desconhecidos.

### (d) Aprofundamento (§6.2) — sem aprofundar a janela de U2 fica larga; com aprofundar ela colapsa
Nó residual (§0): τ ≈ 7,16e−28; expoentes aprofundados {7:32, 11:26,
13:24, 31:18, 97:14, 52361:6}; pmin 1,792525312404 → 1,799999982440
(= p_sup). Intervalo de δ_verd: antes [9,755e−9, 4,170e−3] (largura
4,170e−3); depois largura 3,951e−28 (alvo O(T⁻³) ~ 4,3e−27).
Janela de U2: q=102507541: sem aprofundar largura 825.526.592.413.945;
com aprofundar 632.964. q=150000001 e q=200000033: morrem com
aprofundar (largura 0), vivem sem. Amostra 60 primos no início da
banda: largura média 5,67e13 → 16.419,5; mortos 0/60 nos dois casos.
**Amostra 60 primos espalhados pela banda: sem aprofundar 0/60 mortos
(largura média 4,36e8); com aprofundar 60/60 mortos.** Nó sintético
com tetos M (δ=0,0024, T=2551, τ≈1,2e−11): δ−δ* ≈ 5,593e−13;
q=431: largura 36.822 → 16; q=641 e q=757 morrem com aprofundar.

## 3. Teste do teto (Prop. 4.1)

### 3.1 A imprecisão do §10: o teste literal é falso em N arbitrário

O programa que implementa o teto usa P = C ∪ {3} e c_r = 1 se r=5,
0 senão. Para N arbitrário com τ = σ(N)/N, vale
v_r(σ(N)) = a_r + v_r(τ), e o Lema 2.2 generalizado põe os primos de
σ(N) em S ∪ primos(num τ). O teto **generalizado** A_τ usa
P_τ = C ∪ primos(num τ) e c_r(τ) = −v_r(τ); esse é teorema para todo
N de expoentes pares, e coincide com o teto do programa quando τ=9/5.
O teste literal A_prog ≥ a_r em N arbitrário é **falso em geral**:
na rodada aleatória (§3.2) ele falha em 5.079 de 9.000 instâncias
(56,4%). Exemplos mínimos de falha: N=[(11,8),(29,10)], r=11,
τ=102743442210244636971919/90182331758837023435081, a_r=8, A_prog=2;
N=[(31,10),(37,4),(47,8)], r=47, a_r=8, A_prog=0.
Contraexemplo pequeno já conhecido: N=[(11,2),(13,2),(47,2)], r=11:
v_11(σ(N)) = 0 ≠ a_11 − c_11 = 2. Por isso todo o teste aleatório e o
exaustivo abaixo usam A_τ, e as "detecções" de variante só contam
quando medidas com A_τ. (As instâncias V1/V2 construídas na versão
anterior deste script foram descartadas como refutações: violavam a
hipótese (2') do Passo 2 — os t_i de q=11 e q=67 não estavam em
S ∪ {3}. A aritmética delas, A_V1=6 < a_7=7 e A_V2=4 < a_7=5, mede o
teto literal fora das hipóteses, não a variante.)

### 3.2 Reprodução do fenômeno (teste aleatório do §10, com A_τ) — PASSOU

3 categorias × 3.000 instâncias (9.000 no total): teto generalizado
correto 0 falhas; teto atingido (A == a_r) em 1.745 (19,4%) — abaixo
do ">1/4" do artigo porque o gerador aqui é menos sintonizado
r-adicamente, o que só torna o teste menos favorável às variantes.
Quedas de teto (A_var < A): V1=3648, V2=225, V3=3812. **Detecções
das variantes (A_var < a_r): V1=0, V2=0, V3=0 — o fenômeno está
reproduzido**: as variantes erradas passam no teste do Fifka porque
a folga esconde a queda de λ.

### 3.3 Exaustivo pequeno (A_τ) — PASSOU

68.544 instâncias (primos ≤23, expoentes {2,4}, todos os splits
fixo/livre/desconhecido): falhas do correto 0; atingido 16.887;
detecções das variantes 0.

### 3.4 Teste forte, camada 1 (D1): refutação direta do Passo 2 — MATA AS 3 VARIANTES

A afirmação do Passo 2 é de contagem pura: para q desconhecido,
j = v_r(a_q+1) ≤ λ(W, s−1); para q conhecido,
j ≤ λ(W^(q), s). As variantes trocam s−1 → s−2 (V1) e s → s−1 (V2).
O teste enumera configurações (r, C, q, a_q) com j ≥ 1, exibe os
primos primitivos t_i | Φ_{r^i}(q) (um por nível, por fatoração) e os
coloca em S (os que já estão em C ficam conhecidos, os demais são
desconhecidos; s é contado a partir daí). Uma configuração com
j > λ_variante (e j ≤ λ_correto) refuta a variante, independentemente
de qualquer N completo.

Resultado: 1.099 configurações testadas (161 ignoradas por falta de
t_i explícito — em geral Φ_{r²}(q) sem fator primitivo pequeno, ex.
q=11, r=7); **falhas da afirmação correta: 0**; refutações:
**V1=861, V2=136, V3=997**. Refutações mínimas (todas com j=1,
λ_correto=1, λ_variante=0):
- V1: r=5, C=[5], q=7, a_q=4, t_1=2801 (Φ_5(7)=2801, primo,
  ord_2801(7)=5), s=2 (desconhecidos {7, 2801}), W_1=0.
- V2: r=5, C=[5,7], q=7, a_q=4, t_1=2801 como único desconhecido
  (s=1), W^(7)_1=0.
- V3: refutada por ambas as vias (conta 997 = refutações via V1 ou V2).
Refutações com j=2 também existem, ex. r=7, C=[5,7,29], q=23, a=146,
t_1=29 ∈ C, t_2=197 (Φ_49(23) tem o fator primitivo 197,
ord_197(23)=49), s=2, λ_correto=2, λ_variante=1. (Φ_7(23)=29×5336717;
Φ_7(53) também tem fator 29; 197 é t_2 compartilhado de q=23, 37, 53.)

### 3.5 Teste forte, camada 2 (D2): busca end-to-end — 0 detecções, obstrução documentada

A busca constrói N completos com (1) imposta por construção
(a_r := V + c_r, V = Σ_{q≠r} v_r(σ(q^{a_q}))) e (2') verificada
(todos os t_i em S ∪ {3}, por fatoração), e procura
A_variante < a_r ≤ A_correto. 184.634 candidatos construídos, 1.895
instâncias válidas examinadas: **detecções V1=0, V2=0, V3=0**.
Menor margem A_variante − a_r: 0 em todas (instâncias atingidas, ex.
N=[(5,2),(7,2),(11,2),(23,2)], r=7, C=[5,7,23], U=[11], a_r=2, A=2).

**Por que o end-to-end não detecta (análise de folga).** Para detectar
é preciso folga total < queda total de λ. Os t_i necessários à
validade (2') ou entram como desconhecidos — e cada um carrega folga
ω_r(t_i)+λ ≥ 2, enquanto a queda é ≤1 por desconhecido — ou entram
como conhecidos — e inflam W_1 (t_i ≡ 1 mod r), elevando λ e quebrando
o aperto v=λ dos termos justos. O único primo justo *e ativo* para
r=7 é q=11 (w=ω=1 com ord_7(11)=3, ímpar; q=13 tem w=ω=1 mas ordem
par, logo seu termo r-ádico é sempre 0), mas seu t_2 (Φ_49(11),
44 dígitos) não tem fator primitivo ≤ 3.000.000. Em todas as rotas tentadas (V1 com j=1 e j=2, V2 com
primo livre justo, t_i compartilhados como 29 e 197), a folga dos t_i
supera a queda. Isso espelha o que o próprio artigo admite na §10
para a cauda do passo de região: 7 de 21 mutações só são pegas por
checagens de lema, pois nenhum alvo plantado alcança a cauda. Aqui o
teste que mata as variantes é o (D1), no nível do lema; o (D2)
documenta que a instância end-to-end justa é estruturalmente
obstruída no regime pequeno.

## 4. Testes diferenciais — 0 divergências

Duas implementações independentes, cada uma escrita diretamente dos
enunciados (sem copiar a outra), comparadas em milhares de casos:
- (a) listagem saturada (Regra 6.6(ii)) vs referência: 50.215 casos
  (empty 44.976, hi 2.709, free 2.530).
- (b) aprofundamento (§6.2) vs referência: 2.000 casos.
- (c) lower lift (Regra 6.1) vs referência: 3.000 aleatórios + 12
  bordas de igualdade (s=1 estrito vs s≥2).

## 5. Achados

1. **Lema 5.5(ii), 2ª frase, FALSA como escrita** (ver §1): o filho
   s'=0 pode conter N0. Correção: descartar κ e decidir por busca
   exata (R2); nunca matar o nó por essa frase.
2. **§10: o teste literal do teto é falso em N arbitrário** (ver
   §3.1): o teste do artigo só vale com o teto generalizado A_τ
   (P_τ = C ∪ primos(num τ), c_r(τ) = −v_r(τ)). O teste literal falha
   em 5.079 de 9.000 instâncias aleatórias (56,4%). Isso não invalida
   o resultado do artigo — o teto correto (generalizado) passa em
   100% — mas é uma imprecisão na descrição do teste da §10: quem
   reproduzir o teste literalmente (A_prog ≥ a_r em N arbitrário)
   encontrará "falhas" do teto correto que são artefato do arnês,
   não do lema.
3. **O teste do Fifka não detecta as 3 variantes** (§3.2–3.3):
   fenômeno reproduzido com A_τ (0 detecções em 9.000 aleatórias e
   68.544 exaustivas, com quedas de teto reais: V1=3648, V2=225,
   V3=3812).
4. **O teste forte (D1) mata as 3 variantes** (§3.4): 861/136/997
   refutações diretas do Passo 2, com a versão correta passando em
   todas as 1.099 configurações.
5. Nada mais quebrou: todos os demais lemas passaram nas checagens e
   no passo adversarial, e os testes diferenciais tiveram 0
   divergências.

## 6. Veredito da Etapa 0

**Completa, com duas ressalvas registradas.** Todos os lemas
checados passam por força bruta, exceto a 2ª frase do Lema 5.5(ii),
falsa como escrita (achado 1 — lacuna localizada, com correção
prescrita: descartar κ, decidir por busca exata). O teste do teto
está fechado: o fenômeno da §10 foi reproduzido com o teto
generalizado, e o teste forte (D1) mata as 3 variantes com a versão
correta passando em tudo. A camada end-to-end (D2) não produziu
detecções, com a obstrução estrutural documentada em §3.5 — não é
um bloqueio da Etapa 0, porque o que o teste forte precisa matar é
a afirmação de contagem do Passo 2, e isso o (D1) faz. A imprecisão
do §10 (achado 2) fica registrada para a Etapa 1: qualquer
reimplementação do teste de robustez deve usar A_τ, não A_prog.

## 7. Execução completa (run_all.py)

`python3 run_all.py` em 2026-12-01, total 6m27s (o Prop. 4.1 sozinho
leva 4m21s–4m44s por causa da busca end-to-end e da fatoração dos
Φ_{r²}):

| Script | Tempo | Resultado |
|---|---|---|
| Lema 3.5 (índice) | 61,9s | OK |
| Lema 5.5 (hi) | 1,2s | FALHOU — por desenho (contraexemplo §1) |
| Lema 5.6 (s=2) | 7,2s | OK |
| Lema 5.8 (cadeia segura) | 7,7s | OK |
| Lema 6.3 (tetos L_i) | 3,4s | OK |
| Lema 6.7 (teste inteiro) | 2,4s | OK |
| Lema 6.10 / Regra 6.11 / Lema 6.12 | 31,4s | OK |
| Prop. 4.1 (teto de expoente) | 260,7s | OK |
| Passo adversarial | 8,6s | OK |
| Testes diferenciais | 2,4s | OK |

`run_all.py` retorna código 1 porque `check_lemma55.py` sai com
código 1 de propósito (a falha da 2ª frase do Lema 5.5(ii) é o
achado, não um erro do script). 9 de 10 scripts passam; o décimo
falha exatamente onde deve falhar.
