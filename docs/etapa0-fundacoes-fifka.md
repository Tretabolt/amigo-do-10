# Etapa 0 — Fundações da reprodução de Fifka (ω(N) ≥ 11)

Data: 2026-12-01. Estado: **COMPLETA, com duas ressalvas registradas** (ver §8).
Nenhuma linha de busca foi escrita nesta etapa.

## 0. O que foi feito e como

Re-derivação com prova própria de todos os lemas da maquinaria da banda
de Fifka (arXiv:2611.28126 v1, 19 páginas, texto integral lido), checagem
por força bruta de cada lema contra enumeração direta, passo adversarial
e testes diferenciais — antes de qualquer código de busca.

- Fontes: texto integral do preprint em
  `fifka-reproducao/etapa0/fifka-paper.txt`; plano em
  `~/workspace/your_files/plano-reproducao-fifka.md`; nota do repo em
  `~/workspace/solitary10/literature/note_2611.28126.md`.
- Provas longas (forma completa, com hipóteses explícitas, onde pode
  falhar e veredito): `fifka-reproducao/etapa0/provas-secao3-5.md`
  (Seções 3–5 + Prop. 4.1) e `fifka-reproducao/etapa0/provas-secao6.md`
  (Seção 6). Este documento é a síntese: traz os vereditos, os passos
  decisivos de cada prova, os números das checagens e os achados.
- Checagens: scripts em `fifka-reproducao/etapa0/checks/` (README de
  como rodar; `python3 run_all.py`), relatório completo em
  `fifka-reproducao/etapa0/relatorio-checagens.md`.
- Disciplina: cada prova foi escrita do zero, a partir das definições,
  com passos próprios (não paráfrase do esboço do artigo); cada
  checagem parte dos **enunciados**, não das provas; tudo em aritmética
  exata (`int`/`Fraction`; `sympy` só para primalidade/fatoração de
  inteiros pequenos).
- Restrições respeitadas: nenhum código do Fifka foi baixado, lido ou
  rodado; nenhum código de busca/certificador foi escrito; nada em
  `~/workspace/solitary10` foi modificado; nada foi empurrado ao GitHub.

Convenções: N é um amigo de 10 (σ(N)/N = 9/5, N ≠ 10); pelo Teorema W
(Ward) N é ímpar, quadrado perfeito, 3 ∤ N, menor primo 5, expoentes
pares ≥ 2. I(n) = σ(n)/n; I(p^a) = (p^{a+1}−1)/(p^a(p−1)), crescente em
a, com limite sup(p) = p/(p−1). Nó 𝓝 = (C, s, ℓ, F, m, M, κ); U₁ < … < U_s
os desconhecidos; p_min, p_sup, R = (9/5)/p_sup, δ = R − 1 como em (3.1)
do artigo. R* = (9/5)/∏x_p = n*/m* em termos mínimos, com x_p ≥ I_p
frações simples. Saturado: ∏_{i<s} sup(U_i) ≥ R*.

## 1. Vereditos

| Item | Prova própria | Força bruta | Veredito |
|---|---|---|---|
| Lema 3.5 (índice) | PROVADO | PASSOU | **PROVADO** |
| Lema 5.5 (hi) | (i) PROVADO; (ii) 2ª frase LACUNA | (i) PASSOU; (ii) 2ª frase FALHOU | **LACUNA LOCALIZADA** |
| Lema 5.6 (s = 2, ramo (c)) | PROVADO | PASSOU | **PROVADO** |
| Lema 5.8 (cadeia segura, s ≥ 3) | PROVADO | PASSOU | **PROVADO** |
| Prop. 4.1 (teto, L_i por desconhecido) | PROVADO | PASSOU (com correção do teste, §4.2) | **PROVADO** |
| Aprofundamento (§6.2), τ = 1/(n_f·T³) | PROVADO | PASSOU (janela medida, §4.4) | **PROVADO** |
| Lema 6.3 (tetos do caso não saturado) | PROVADO (mais forte: U_i ≤ L_i − 1) | PASSOU | **PROVADO** |
| Regra 6.5 (passo de região) + herança | PROVADO | PASSOU (herança, §4.3) | **PROVADO** |
| Lema 6.7 + Regra 6.6(ii) (teste inteiro) | PROVADO | PASSOU | **PROVADO** |
| Lema 6.10 / Regra 6.11 / Lema 6.12 | PROVADO | PASSOU | **PROVADO** |
| Prop. 7.1 (correção do fecho) | PROVADO | PASSOU (números confirmados) | **PROVADO** |

A única falha em toda a Etapa 0 é a 2ª frase do Lema 5.5(ii) — encontrada
duas vezes, por dois caminhos independentes: na análise da prova (§2.2)
e por contraexemplo explícito na força bruta (§3, §4.1). A correção está
prescrita e não se propaga à §6.

## 2. Provas próprias (passos decisivos)

As provas completas estão nos dois arquivos citados em §0. Aqui, o
essencial de cada uma — o que foi provado, como, e onde poderia falhar.

### 2.1 Lema 3.5 (índice) — PROVADO

(a) ∏ sup(U_i) > (9/5)/I_C ≥ R: da equação do produto
9/5 = I_C·∏ I(U_i^{a_i}) e de I(U_i^{a_i}) < sup(U_i), com I_C ≤ p_sup.
Ressalva de enunciado: a desigualdade estrita exige s ≥ 1 (com s = 0 o
produto é vazio e vale igualdade). Sem impacto: todas as aplicações têm
s ≥ 1.

(b) Se ∏ sup(V_i) > ρ (1 < ρ ≤ 2), então V_1 < 1 + 2j/(ρ−1). Prova
própria por soma geométrica (não a rota exp/log do artigo): de
sup(V_1)^j > ρ tira-se t = ρ^{1/j} e usa-se ρ − 1 = (t−1)(1+t+…+t^{j−1})
com cada parcela < 2 — é aí que entra ρ ≤ 2. A constante 2j vem daí.
Ponto de carga: sem ρ ≤ 2 a forma enunciada é falsa.

### 2.2 Lema 5.5 (hi) — (i) PROVADO; (ii) 2ª frase LACUNA

(i) p_min·I(h²) ≤ 9/5, estrito se s ≥ 2: I(U_1^{a_1}) ≥ I(U_1²) ≥ I(h²)
(crescente em a, decrescente em x), e 9/5 = I_C·I(U_1^{a_1})·∏_{i≥2}… ≥
p_min·I(h²)·∏_{i≥2}…, com o produto valendo 1 se s = 1 e > 1 se s ≥ 2.
Ponto fino: o caso de igualdade com s = 1 **não** é vazio — força
a_1 = 2 e U_1 = h — e o lema corretamente não o mata. A condição
"s ≥ 2" no caso de igualdade é exata.

(ii), primeira frase, PROVADO: se nenhum primo fixado é ≤ h, então
U_1 ∉ P, U_1 continua desconhecido e continua sendo o menor; a
restrição vale no filho.

(ii), **segunda frase, LACUNA**: "se P contém todos os s desconhecidos,
o filho é vazio". A prova do artigo diz só "a contradiction", sem dizer
com o quê. Sob a leitura provável (as duas condições são incompatíveis)
a frase é verdadeira mas trivial; sob a leitura literal (o filho com
s′ = 0 é vazio) ela **não segue** das hipóteses — esse filho é decidido
pela busca exata (R2), que existe justamente para testar nós totalmente
fixados, e um amigo genuíno cujos primos foram todos fixados pelo fecho
pertenceria a ele. **Regra segura a anotar: ao fixar todos os
desconhecidos, descartar κ e rodar R2; nunca matar o nó com base nessa
frase.** A lacuna não se propaga à §6, porque o uso real (Def. 6.4) só
precisa da primeira frase.

### 2.3 Lema 5.6 (s = 2, ramo (c)) — PROVADO

U_1 < 1 + 4/δ é o Lema 3.5(b) com j = 2, ρ = R. Para U_2: como
U_1 > B_min, sup(U_1) < R; ponha ρ_2 = R/sup(U_1) > 1; por 3.5(a),
sup(U_2) > ρ_2; e ρ_2 = n(U_1−1)/(m·U_1) é fração > 1 com denominador
m·U_1, logo ρ_2 − 1 ≥ 1/(m·U_1) pelo Lema 2.6, donde U_2 < 1 + m·U_1.
Ponto de carga: a estrita U_1 > B_min — se U_1 = B_min, ρ_2 ≤ 1 e não
há cota para U_2 (é por isso que U_1 ≤ B_min vai para os ramos (a)/(b)).
Também: p_sup < 9/5 é indispensável (sem ele, B_min nem existe).

### 2.4 Lema 5.8 (cadeia segura, s ≥ 3) — PROVADO

Com 1 + η = (9/5)/(p_sup·sup(ℓ+1)^{s−1}) e η > 0: todos os desconhecidos
excedem ℓ, logo sup(U_i) ≤ sup(ℓ+1) para i < s; por 3.5(a),
sup(U_s) > R/sup(ℓ+1)^{s−1} = 1 + η, isto é, U_s < 1 + 1/η; os demais
são menores que U_s. Ponto de carga: η > 0 (se η ≤ 0, nenhuma cota).
A hipótese s ≥ 3 é de escopo — a prova vale para s ≥ 2. Como teto
inteiro, ⌊1+1/η⌋ é sempre seguro (superestima no máximo 1, na direção
segura). A banda é U_1 ∈ (B_min, T_safe].

### 2.5 Proposição 4.1 (teto de expoente, L_i por desconhecido) — PROVADO

Re-derivada em 4 passos próprios: (0) identidade de valoração
v_r(σ(N)) = a_r − c_r, com c_5 = 1, c_r = 0 para r ≠ 5 (de
σ(N) = 9N/5); (1) cota de uma parcela por LTE — v_r(σ(q^a)) ≤
ε(q)·w_r(q) + v_r(a+1), com ε(q) = 1 se ord_r(q) é ímpar e q ≢ 1
(mod r), 0 caso contrário (expoente par ⇒ ordem par nunca divide a+1);
(2) contagem dos níveis v_r(a+1) com λ e os primos primitivos t_i de
Φ_{r^i}(q) — cada nível exige um primo primitivo distinto ≡ 1
(mod r^i) em S ∪ {3}, donde j ≤ λ(W, c); (3) o nível de Wieferich por
desconhecido: as soluções de x^{r−1} ≡ 1 (mod r^t) são exatamente
y^{r^{t−1}} mod r^t, uma por classe não-nula mod r, e m_t(r) é
não-decrescente em t, donde U ≤ L implica w_r(U) ≤ ω_r(L).

**A generalização por desconhecido é válida porque os L_i entram
somente no Passo 3**, aplicado separadamente a cada desconhecido,
enquanto o Passo 2 conta primos (s−1 outros), nunca tamanhos. Perigos
de uso (para a Etapa 1): usar um único L = min seria **incorreto**
(max seria correto mas mais fraco); o termo λ(W, s−1) soma-se **s
vezes**, uma por desconhecido; A é **condicional por amigo** (só vale
para amigos com U_i ≤ L_i — a cauda da Regra 6.5 é o mecanismo que
protege isso); explicitar L_i ≥ 2 (senão ω_r é máximo de conjunto
vazio) e s ≥ 1.

**Correção do Cor. 6 de Thackeray — verificada no original e
localizada.** Lido o Cor. 6 em arXiv:2310.15900v2: a hipótese é "each
prime factor q of n such that q > r satisfies v_q(σ₋₁(n)) = 0", e o
salto está no passo "so q_{r^i} > r, so v_{q_{r^i}}(n) =
v_{q_{r^i}}(σ(n)) > 0" — a igualdade é a hipótese aplicada a q_{r^i},
mas só se sabe que q_{r^i} | σ(n), não que q_{r^i} | n. É uma lacuna
real na prova original, fechada pela hipótese corrigida (todo primo
q > r, ou fatores primos q > r de σ(n)). Na Prop. 4.1 ela entra no
Passo 2 (colocação dos t_i em S ∪ {3}) e, para amigos de 10, é suprida
gratuitamente pelo Lema 2.2 (σ(N) = 9N/5; e t_i > r ≥ 5 dá t_i ∈ S).

### 2.6 Aprofundamento (§6.2) — PROVADO

Com T = ⌊1 + 2s/δ⌋ (U_1 ≤ T por 3.5(b)) e τ = 1/(n_f·T³), ramificar
os expoentes livres até I_p/I(p^{a_p}) − 1 ≤ τ para todo primo livre.
Provado: p_sup/p_min − 1 ≤ e^{T⁻³} − 1 ≤ 2·T⁻³, e δ, δ* (de R*) e o
déficit verdadeiro δ_verd concordam a menos de 3·T⁻³. **De onde sai o
3:** os termos de segunda ordem cancelam entre restrição (sup) e
equação (I(·²)) — a primeira diferença é de terceira ordem,
sup(U) − I(U²) = 1/(U²(U−1)) — e a largura da janela de U_2 é
∼ (δ−δ*)·T². Com τ ∼ T⁻² a largura seria O(1) e o teste não mataria;
com T⁻³ é O(T⁻¹). Ilustração numérica (T = 200): largura 0,015 com
δ−δ* = T⁻³ vs 1,03 com T⁻². Ressalva de borda: n_f = 0 deixa τ
indefinido (aprofundamento vazio, precisa de tratamento explícito).

### 2.7 Lema 6.3 (tetos do caso não saturado) — PROVADO

Para um amigo não saturado, U_i ≤ L_i com L_1 = T e
L_{t+1} = 1 + 2(s−t)·m*·∏_{i≤t} L_i. Prova em 3 passos: (1) R*_t =
R*/∏_{i≤t} sup(U_i) > 1 (não saturado); (2) R*_t =
n*·∏(U_i−1)/(m*·∏U_i) é fração > 1 com denominador
D = m*·∏_{i≤t} U_i, logo R*_t − 1 ≥ 1/D pelo Lema 2.6; (3) por 3.5(a),
∏_{i>t} sup(U_i) > R*_t, e 3.5(b) com j = s−t dá
U_{t+1} < 1 + 2(s−t)/(R*_t−1) ≤ 1 + 2(s−t)·D. Indução em t (o lado
direito cresce com U_1…U_t) fecha. Verificado passo a passo: R* > 1
segue da existência de amigo não saturado; o fator 2 vem de 3.5(b) com
ρ ≤ 2 (via R ≤ 45/31); o +1 em L_{t+1} é load-bearing; o Lema 2.6 não
exige termos mínimos. **Mais forte que o enunciado: U_i ≤ L_i − 1.**

### 2.8 Regra 6.5 (passo de região) + herança — PROVADO

Para um primo livre r ≤ 10⁶, com A o teto da Prop. 4.1 sob os L_i do
Lema 6.3: filhos exatos a_r ∈ [m(r), A] e um filho cauda (a_r > A) com
a restrição [h, s−1, R*], onde h = min(T, max{U : sup(U)^{s−1} > R*}).
Um amigo na cauda não pode ser não saturado (senão o Lema 6.3 daria
U_i ≤ L_i e a Prop. 4.1 daria a_r ≤ A); logo é saturado:
∏_{i<s} sup(U_i) ≥ R*; e como sup(U_1) > sup(U_2), sup(U_1)^{s−1} >
∏_{i<s} sup(U_i) ≥ R*, donde U_1 ≤ h. Hipóteses: s ≥ 3, R* > 1,
r ≤ 10⁶, A com os **mesmos** L_i do Lema 6.3.

Herança (Def. 6.4): provado que descartar restrição é sempre correto
(sem hipóteses). Três contraexemplos concretos de herança errada foram
construídos (ver §4.3): manter a 2ª parte após fixar um primo; manter
o hi após fixar primo ≤ h; herdar inalterada após listar U_1 = q.
**Achado de redação:** a frase "pass the constraint on unchanged to
every child" é ambígua — lida literalmente mandaria herdar inalterada
nos filhos listados, o que o contraexemplo mostra ser incorreto; a
segunda metade da frase (filhos listados seguem a Regra 6.6) é que
resolve. Na implementação, a herança tem que ser uma regra explícita
(fixou U_1 = q → transformar por 6.6), não "passar adiante".

### 2.9 Lema 6.7 + Regra 6.6(ii) (teste inteiro) — PROVADO

Sob [h, k, ρ_0] com k = 2 (s = 3): sup(U_2) ≥ ρ dá U_2 ≤ ρ/(ρ−1);
H(q) = ⌊ρ/(ρ−1)⌋; se H(q) ≤ q, impossível; e 9/5 = I_C·I(q^{a_1})·
I(U_2^{a_2})·I(U_3^{a_3}) > p_min·I(q²)·I(H(q)²) (I_C ≥ p_min;
I(q^{a_1}) ≥ I(q²); I(U_2^{a_2}) ≥ I(U_2²) ≥ I(H(q)²); I(U_3^{a_3}) > 1),
logo se (6.3) vale, o filho é vazio. A forma inteira foi derivada
passo a passo: ρ = n(q−1)/(mq), ρ − 1 = d/(mq) com
d = n(q−1) − mq (ρ > 1 ⟺ d > 0), ρ/(ρ−1) = n(q−1)/d,
H(q) = ⌊n(q−1)/d⌋; e I(x²) = (x²+x+1)/x², donde (6.3) vira
a(q²+q+1)(H²+H+1) ≥ b·q²·H² ao multiplicar por b·q²·H² > 0.
Arredondamento: **o piso é o teto inteiro exato; o teto (para cima) é
correto-mas-fraco; piso−1 é INCORRETO** (mata filhos vivos) — a classe
de erro `<` vs `≤` (§4.3). Sinal: `≥` é correto e ótimo (a desigualdade
verdadeira é estrita, graças a I(U_3^{a_3}) > 1); `>` seria
correto-mas-fraco. Exigência: inteiros exatos; float proibido aqui.

### 2.10 Lema 6.10, Regra 6.11, Lema 6.12, Prop. 7.1 — PROVADO

Lema 6.10: um cofator composto que não é potência de primo tem ≥ 2
fatores primos distintos; cada um divide σ(p^{F(p)}), logo está em
S ∪ {3} (Lema 2.2); não é 3 nem está em C (removidos), logo é
desconhecido. Regra 6.11: pins distintos + cada c ∈ F contribui ≥ 2
desconhecidos distintos (não pins, pois gcd(c, P) = 1; sem
compartilhar entre membros, pois coprimos) ⇒ ≥ #pins + 2#F
desconhecidos; se > s, o nó é vazio. Lema 6.12: com nenhum pin e
2#F = s, os membros de F contêm ≥ 2#F = s desconhecidos distintos —
são todos — e nenhum membro pode ter um terceiro fator primo distinto.
Prop. 7.1: confirmada numericamente com aritmética exata —
σ(1091²) = 1191373 (primo); σ(50038757²) = 2503877252143807 (52 bits)
= 1191373 × 2101673659 (primo); a contagem antiga 1 + 2 = 3 > 2
descarta incorretamente; a regra corrigida (gcd(c, P) = 1) não
descarta. Verificado ainda o teto d < 10⁵ do §7: sob φ(d) ≤ 2000, o
maior d é 9240. Ressalvas: o Lema 6.10 é sensível ao instante (vale na
produção do cofator; o gcd com **todos** os pins faz a ponte no uso);
a coprimalidade de F só está provada para cofatores de um mesmo primo
— para primos distintos exige checagem por gcd.

## 3. Checagem por força bruta (resultados exatos)

Cada lema verificado por enumeração direta a partir do enunciado,
independente da prova. Números-âncora do nó residual, verificados
exatamente: C = [5,7,11,13,31,97,52361], s = 3, fixos {5:2}:
p_sup = 63452159381/35251200000 ≈ 1,79999998244;
δ = 619/63452159381 ≈ 9,755e−9; B_min = B′ = 102507528;
T = L_1 = 615045164; T_safe = 205015056;
banda (B_min, T_safe] = 5.443.620 primos; (B_min, L_1] = 26.171.279 primos.

| Lema | Cobertura | Resultado |
|---|---|---|
| 3.5 (índice) | (a) 8.000 checagens; (b) 3.268.105 checagens, premissa verdadeira em 2.197.569, maior razão V₁/teto = 0,6835; Obs. 3.6: 2.000 | PASSOU |
| 5.5 (hi) | (i) 133.848 exaustivas; 576 igualdades p_min·I(h²)=τ, todas com s=1, 0 com s≥2; estritas s≥2: 93.440; monotonicidade 20.076; (ii) 1ª frase: 340.272 conjuntos de pins | (i) PASSOU; (ii) 2ª frase **FALHOU** (§4.1) |
| 5.6 (s = 2) | 258 nós, 4.922 pares (U₁,U₂); maior razão U₁/L₁ = 0,4955; maior razão U₂/(1+mU₁) = 0,9913 (quase justo); menor folga de ρ₂−1 ≥ 1/(mU₁) = 0 (o passo do denominador é justo em ao menos um caso) | PASSOU |
| 5.8 (cadeia segura) | 4.491 nós (η>0, 1+1/η≤300); 949.797 tuplas; premissa verdadeira em 1.449; maior razão U/(1+1/η) = 0,9379; η(ℓ) estritamente crescente em 27.930 passos | PASSOU |
| 6.3 (tetos L_i) | 24.192 instâncias com R*>1, 0 saturadas na enumeração pequena, 24.192 não saturadas, 0 violações U_i>L_i; (6.1) e indução verificadas em 52.864 passos; maior razão U_i/L_i = 0,4857; instâncias saturadas construídas (U₁=101, U₂=1009): limiar exato t* = 1029268; 204 saturadas, 210 não saturadas ao redor; **exatamente 1 virada** de classificação, entre os primos 1029263 e 1029277 | PASSOU |
| 6.7 (teste inteiro) | 6.000 pares aleatórios + 39.353 exaustivos (q≤100, ρ₀=n/m, m<60); equivalência forma inteira ↔ forma fracionária em todos; H≤q em 6.000/6.000 aleatórios (e 36.132/38.031 exaustivos); mata 3.652/6.000 (aleatório); bordas d=0 (ρ=1) e d=1 verificadas (26 casos); 0 igualdades exatas do teste inteiro em 8.632 pares | PASSOU |
| 6.10 / 6.11 / 6.12 (cofatores) | Lema 6.10: 220 cofatores de σ(p^a) (p≤200, a∈{2,4,6,8,10}); 20 compostos não-potência, todos com ≥2 fatores primos distintos, todos desconhecidos; 35 cofatores justos reais (ex.: σ(19¹⁰) → 6471681049901 = 104281×62060021; σ(67⁶) → 91828963717 = 175897×522061). Regra 6.11: 3.000 famílias; disparos verificados 10.935/10.935; fronteiras (pins+2#F==s) com atribuição exata: 3.000; família inválida exibida: c₁=100003×100019, c₂=100019×100043 compartilham 100019 (contagem ingênua 4, necessidade real 3). Lema 6.12 (s=4): cofatores de σ(19¹⁰) e σ(41¹⁰), coprimos, 4 desconhecidos dividem o produto | PASSOU |
| Prop. 4.1 (teto) | Aleatório 9.000 instâncias (3×3.000) com o teto generalizado A_τ: 0 falhas, atingido em 1.745 (19,4%); exaustivo 68.544 instâncias (primos ≤23, expoentes {2,4}): 0 falhas, atingido 16.887; teste forte D1: 1.099 configurações, 0 falhas do correto, refutações V1=861, V2=136, V3=997; D2: 184.634 candidatos, 1.895 instâncias válidas, detecções 0 (obstrução documentada, §4.2) | PASSOU (com a correção do teste, §4.2) |

`run_all.py`: 6m27s na rodada do autor das checagens; **9 de 10 scripts
passam; o décimo (Lema 5.5) falha exatamente onde deve falhar** —
`check_lemma55.py` sai com código 1 de propósito (o contraexemplo é o
achado, não um erro do script), e `run_all.py` retorna 1 por isso.

## 4. Passo adversarial — o que foi tentado e o que quebrou

### 4.1 Achado 1 — Lema 5.5(ii), 2ª frase, FALSA como escrita

Contraexemplo concreto (força bruta, alvo generalizado τ = I(N₀)):
**N₀ = 5²·7²**, nó C = {5}, s = 1, κ = h = 7, P = {7} contém todos os
desconhecidos → o filho s′ = 0 **contém** N₀, logo não é vazio. A frase
é falsa como escrita; a leitura defensável é só a incompatibilidade das
condições. Correção prescrita: descartar κ e decidir por busca exata
(R2); nunca matar o nó por essa frase. Este achado coincide com a
lacuna localizada na análise da prova (§2.2) — duas vias independentes,
mesma conclusão. Não se propaga à §6 (o uso real só precisa da 1ª
frase), mas vira item de verificação texto↔código: confirmar que a
implementação descarta κ e roda R2 ao fixar todos os desconhecidos.

### 4.2 Achado 2 — §10: o teste literal do teto é falso em N arbitrário; o teste forte mata as 3 variantes

O programa que implementa o teto usa P = C ∪ {3} e c_r = 1 se r = 5,
0 senão. Para N arbitrário com τ = σ(N)/N, vale
v_r(σ(N)) = a_r + v_r(τ), e o Lema 2.2 generalizado põe os primos de
σ(N) em S ∪ primos(num τ). O teto **generalizado** A_τ usa
P_τ = C ∪ primos(num τ) e c_r(τ) = −v_r(τ); esse é teorema para todo N
de expoentes pares, e coincide com o teto do programa quando τ = 9/5.
O teste literal A_prog ≥ a_r em N arbitrário é **falso em geral**:
falha em **5.079 de 9.000** instâncias aleatórias (56,4%). Exemplos
mínimos: N = [(11,8),(29,10)], r = 11, a_r = 8, A_prog = 2;
N = [(31,10),(37,4),(47,8)], r = 47, a_r = 8, A_prog = 0. Contraexemplo
pequeno: N = [(11,2),(13,2),(47,2)], r = 11: v_11(σ(N)) = 0 ≠
a_11 − c_11 = 2 (conferido: σ(N) = 3·7·19·37·61², sem fator 11).
A §10 do artigo diz que o teto "vale para tal alvo, com os primos do
numerador de τ no lugar de 3" — menciona a troca de P, mas não o
ajuste de c_r. **Isso não invalida o resultado do artigo** — o teto
correto (generalizado) passa em 100% — mas é uma imprecisão na
descrição do teste: quem reproduzir o teste literalmente encontrará
"falhas" do teto correto que são artefato do arnês, não do lema.
Qualquer reimplementação do teste de robustez na Etapa 1 deve usar
A_τ, não A_prog.

**O fenômeno do buraco foi reproduzido:** com A_τ, o teste aleatório
do §10 (9.000 instâncias) e o exaustivo (68.544) dão **0 detecções**
das 3 variantes erradas, com quedas de teto reais (V1 = 3648, V2 = 225,
V3 = 3812) — a folga esconde a queda de λ, como o artigo admite.

**O teste forte (D1) mata as 3 variantes:** refutação direta do
Passo 2 — a afirmação de contagem pura j = v_r(a_q+1) ≤ λ(W, s−1)
(q desconhecido) / ≤ λ(W^(q), s) (q conhecido); as variantes trocam
s−1 → s−2 (V1) e s → s−1 (V2). Enumerando configurações (r, C, q, a_q)
com j ≥ 1 e exibindo os primos primitivos t_i | Φ_{r^i}(q): **1.099
configurações, 0 falhas da afirmação correta, refutações V1 = 861,
V2 = 136, V3 = 997.** Refutações mínimas (j = 1, λ_correto = 1,
λ_variante = 0), verificadas à mão: V1: r = 5, C = [5], q = 7, a = 4,
t₁ = 2801 (Φ₅(7) = 2801, primo, ord_2801(7) = 5), s = 2, W₁ = 0;
V2: r = 5, C = [5,7], q = 7, a = 4, t₁ = 2801 como único desconhecido
(s = 1), W^(7)₁ = 0. Com j = 2: r = 7, q = 23, a = 146, t₁ = 29 ∈ C,
t₂ = 197 (ord_197(23) = 49).

**D2 (end-to-end): 0 detecções, obstrução documentada.** A busca
constrói N completos com (1) imposta por construção e (2') verificada:
184.634 candidatos, 1.895 instâncias válidas, detecções 0/0/0, menor
margem 0. Por que não detecta: os t_i necessários à validade ou entram
como desconhecidos — cada um carrega folga ω_r(t_i)+λ ≥ 2, enquanto a
queda é ≤ 1 por desconhecido — ou entram como conhecidos — e inflam
W₁ (t_i ≡ 1 mod r), elevando λ e quebrando o aperto v = λ dos termos
justos. O único primo justo *e ativo* para r = 7 é q = 11, mas seu t₂
(Φ₄₉(11), 44 dígitos) não tem fator primitivo ≤ 3.000.000. Isso espelha
o que o próprio artigo admite para a cauda do passo de região: 7 de 21
mutações só são pegas por checagens de lema, pois nenhum alvo plantado
alcança a cauda. Não é um bloqueio: o que o teste forte precisa matar
é a afirmação de contagem do Passo 2, e isso o (D1) faz.

### 4.3 Arredondamento de H(q), herança e bordas < vs ≤

- **H(q): o piso é correto; o teto é correto mas mais fraco; piso−1 é
  incorreto.** Varredura principal (6.000 casos, H > q em 100%):
  piso mata 5.201; teto perde 0 mortes; teto mata caso vivo: 0.
  Micro-varredura na fronteira (3.000 casos, p_min a 1e−12..1e−3 do
  limiar): **teto perde 802 mortes, teto mata vivo 0; piso−1 mata vivo
  802, piso−1 perde 0.** (Os "3 mortes perdidas por piso−1" da
  varredura principal são artefato do ramo H ≤ q, com t = q → H−1 = q.)
- **Herança:** nó-pai C = {5,7,11}, R* = 2700/2387 ≈ 1,13113, T = 46,
  h = 16; N₀ com U = (13,17,19) satisfaz a restrição
  (sup(13)sup(17) ≈ 1,15104 ≥ R*). Fixar U₁ = 13: herdar a
  parte-produto exigiria sup(17)sup(19) ≈ 1,12153 ≥ R* — **falha**
  (excluiria N₀ incorretamente, por isso a Def. 6.4 a descarta);
  herdar o hi exigiria 17 ≤ 16 — **falha** (por isso o Lema 5.5(ii) só
  mantém o hi se nenhum fixado for ≤ h). Fixar U₃ = 19 (> h): o hi
  continua valendo e a parte-produto também valeria, mas a regra a
  descarta por conservadorismo (descartar é sempre correto). Prop. 7.1:
  a ordem q₁,p₃ com orçamento < 52 bits mata nó que precisa de
  exatamente 2 desconhecidos.
- **Bordas:** 3.5(b): 691.078 casos com premissa verdadeira, 0
  igualdades, maior razão 0,6835. 5.5(i): igualdade p_min·I(h²) = τ
  exibida, sempre com s = 1. 5.6: U₁ = B_min dá sup(U₁) ≥ R (ρ₂ ≤ 1,
  cota de U₂ some) — o `>` estrito é essencial. 6.7: 0 igualdades exatas
  em 8.632 pares.

### 4.4 Aprofundamento — sem aprofundar a janela fica larga; com aprofundar ela colapsa

Nó residual: τ ≈ 7,16e−28; expoentes aprofundados {7:32, 11:26, 13:24,
31:18, 97:14, 52361:6}; p_min 1,792525312404 → 1,799999982440
(= p_sup). Intervalo de δ_verd: antes [9,755e−9, 4,170e−3] (largura
4,170e−3); depois largura 3,951e−28 (alvo O(T⁻³) ~ 4,3e−27). Janela de
U₂: q = 102507541: sem aprofundar largura 825.526.592.413.945; com
aprofundar 632.964. q = 150000001 e q = 200000033: morrem com
aprofundar (largura 0), vivem sem. Amostra 60 primos no início da
banda: largura média 5,67e13 → 16.419,5; mortos 0/60 nos dois casos.
**Amostra 60 primos espalhados pela banda: sem aprofundar 0/60 mortos
(largura média 4,36e8); com aprofundar 60/60 mortos.** Nó sintético
com tetos M (δ = 0,0024, T = 2551, τ ≈ 1,2e−11): δ−δ* ≈ 5,593e−13;
q = 431: largura 36.822 → 16; q = 641 e q = 757 morrem com aprofundar.

## 5. Testes diferenciais — 0 divergências

Duas implementações independentes, cada uma escrita diretamente dos
enunciados (sem copiar a outra), comparadas em milhares de casos:

- (a) listagem saturada (Regra 6.6(ii)) vs referência: **50.215 casos**
  (empty 44.976, hi 2.709, free 2.530).
- (b) aprofundamento (§6.2) vs referência: **2.000 casos**.
- (c) lower lift (Regra 6.1) vs referência: **3.000 aleatórios + 12
  bordas** de igualdade (s = 1 estrito vs s ≥ 2).

## 6. Verificação independente do coordenador

Li o preprint integral (19 páginas) eu mesmo e conferi os passos
decisivos das provas contra o texto. Checagens próprias, em script
descartável (`/tmp/etapa0-spot/spot.py`, aritmética exata):

- Prop. 7.1: σ(1091²) = 1191373 (primo); σ(50038757²) = 2503877252143807
  (52 bits) = 1191373 × 2101673659 — **confirmado**.
- Lema 3.5(b): 20.000 casos aleatórios, 0 violações; pior razão
  (V₁−1)/(teto−1) = 0,5 (a cota tem folga de fator 2, como a prova
  sugere).
- Lema 6.7: equivalência forma inteira ↔ forma fracionária em 5.000
  ensaios, 0 divergências; fórmula H(q) = ⌊n(q−1)/d⌋ em 5.000 ensaios,
  0 divergências.
- Aprofundamento: (1+τ)^{n_f} ≤ 1 + 2/T³ verificado para
  T ∈ {10, 100, 1000, 10⁶}, n_f ∈ {1,2,5,10}.
- Refutação mínima do teste forte (D1) verificada à mão: Φ₅(7) = 2801
  (primo, ord_2801(7) = 5), W₁ = 0, λ(W,1) = 1, λ(W,0) = 0.
- Contraexemplo do Lema 5.5(ii) verificado à mão: N₀ = 5²·7² está no
  filho s′ = 0 (σ(N₀)/N₀ = 1767/1225; o filho contém N₀).
- Contraexemplo do teste literal do teto verificado à mão:
  N = 11²·13²·47² tem σ(N) = 3·7·19·37·61², sem fator 11, logo
  v_11(σ(N)) = 0 ≠ a_11 − c_11 = 2.

**Re-rodada completa da suíte (`run_all.py`) pelo coordenador:**
6m04s, **9/10 OK** — os mesmos números da rodada do autor das
checagens (tempos dentro da mesma faixa: Prop. 4.1 255,5s vs 260,7s;
Lema 3.5 45,1s vs 61,9s). A única "falha" é o Lema 5.5, que falha por
desenho (o contraexemplo é o achado). Reprodução independente da
checagem, não só leitura do relatório.

## 7. Notas de implementação para a Etapa 1 (o que a Etapa 0 deixa de herança)

1. **R*, m*, x_p, T idênticos em toda parte, em aritmética exata** — o
   ponto único mais perigoso: a correção do passo de região descansa
   inteiramente no Lema 6.3 com os mesmos L_i do artigo.
2. **Teste inteiro só em inteiros exatos** — piso é o teto exato;
   piso−1 mata vivos; float proibido aqui.
3. **Herança como regra explícita** — fixou U₁ = q → transformar por
   6.6; nunca "passar adiante" inalterada; testes de mutação para
   herança inalterada e piso−1.
4. **P com todos os pins e gcd verificado** para cofatores de primos
   distintos (a coprimalidade de F só está provada para cofatores de um
   mesmo primo).
5. **Bordas:** n_f = 0 (τ indefinido); R* ≤ 1 (passo de região não usado);
   L_i ≥ 2; s ≥ 1 no Lema 3.5(a); U_1 > B_min estrito no Lema 5.6.
6. **Lema 5.5(ii), 2ª frase:** ao fixar todos os desconhecidos,
   descartar κ e rodar R2; nunca matar o nó por essa frase. Item de
   verificação texto↔código (Etapa 0.5, se o Dan autorizar ler o código
   do Fifka sem rodar).
7. **Teste de robustez do teto na Etapa 1:** usar A_τ, não A_prog
   (§4.2); o teste forte (D1) é o que mata as variantes — a camada
   end-to-end (D2) é estruturalmente obstruída no regime pequeno.

## 8. Veredito da Etapa 0

**COMPLETA, com duas ressalvas registradas.**

Critério de saída do plano (0.1–0.4): todos os lemas com prova própria
+ checagem por força bruta passando + passo adversarial sem achado de
correção — **cumprido, exceto pelas duas ressalvas abaixo, que são
achados, não bloqueios:**

1. **Lema 5.5(ii), 2ª frase, falsa como escrita** (§2.2, §4.1).
   Lacuna localizada, correção prescrita (descartar κ, decidir por R2),
   sem propagação à §6. Vira item de verificação texto↔código na
   Etapa 1 (ou na Etapa 0.5).
2. **§10: o teste literal do teto é falso em N arbitrário** (§4.2).
   Imprecisão na descrição do teste, não no teorema: o teto
   generalizado A_τ passa em 100% das instâncias, e o teste forte (D1)
   mata as 3 variantes. Fica registrado para a Etapa 1.

Nada bloqueia a Etapa 1. O próximo passo é o nó residual (Etapa 1 do
plano): lower lift + aprofundamento + dicotomia + passo de região +
listagem saturada, com plantados de 3–4 desconhecidos dentro e acima da
banda — e a Etapa 1 precisa do aval do Dan para começar, como todas as
etapas.

### O que a Etapa 0 NÃO fez (limites honestos)

- Não leu, baixou ou rodou código do Fifka (proibido nesta etapa).
  A correspondência texto↔código do artigo — onde as revisões dele
  encontraram divergências, corrigidas na v1 — fica por conta das
  revisões dele (por IA, não publicadas) até a Etapa 0.5, se autorizada.
- Não escreveu nenhuma linha de busca. A correção das provas não prova
  que uma implementação as aplica corretamente — isso é o trabalho das
  Etapas 1–3 (plantados e mutações).
- As checagens cobrem instâncias pequenas (primos e expoentes pequenos,
  bandas pequenas). A correção dos lemas em instâncias grandes é
  matemática (as provas), não empírica — as checagens são a rede de
  segurança contra erros de enunciado e de sinal, não a prova.
- A camada end-to-end (D2) do teste forte não produziu detecções, com
  a obstrução estrutural documentada em §4.2. O teste que mata as
  variantes é o (D1), no nível do lema.
- O Lema 3.5(a) precisa de s ≥ 1 para a desigualdade estrita (ressalva
  de enunciado, sem impacto nas aplicações).
