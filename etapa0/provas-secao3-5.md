# Provas próprias — Lema 3.5, Lema 5.5, Lema 5.6, Lema 5.8 e Proposição 4.1 (Fifka, §§3–5)

Etapa 0, item 0.1 (parcial): re-derivação com prova própria dos lemas das Seções 3–5 e da Proposição 4.1 com tetos por desconhecido. Data: 2026-12-01.

Fontes lidas: texto integral do preprint v1 (arXiv:2611.28126) em `fifka-paper.txt`; `plano-reproducao-fifka.md` §§1–3; `solitary10/literature/note_2611.28126.md`. Nenhum código do Fifka foi baixado, lido ou rodado. Nenhum código de busca/certificador foi escrito. Nada em `~/workspace/solitary10` foi modificado.

Método: cada prova abaixo foi escrita do zero, a partir das definições, com meus próprios passos. Onde a prova do artigo tem um salto, eu o preencho ou o sinalizo. Os resultados da §2 do artigo (Teorema W; Lema 2.1, propriedades de I; Lema 2.2, equação do produto/valorações/fecho; Lema 2.3, Lema 2.4 e Cor. 2.5, primos primitivos via Zsygmondy; Lema 2.6, denominador) são tomados como base estabelecida — teoremas clássicos ou elementares já re-derivados pelo projeto — e citados explicitamente onde entram.

Convenções: N é um amigo de 10 (σ(N)/N = 9/5, N ≠ 10); S é o conjunto dos seus primos; nó 𝓝 = (C, s, ℓ, F, m, M, κ); U_1 < … < U_s os primos desconhecidos, a_i os expoentes; I_C = ∏_{p∈C} I(p^{a_p}); p_min, p_sup, R = (9/5)/p_sup, δ = R − 1 como em (3.1); sup(x) = x/(x−1) para x > 1; I(p^a) = (p^{a+1}−1)/(p^a(p−1)).

Checagens numéricas (apoio, não parte da prova): os passos algébricos centrais — a desigualdade da soma geométrica do Lema 3.5(b) (20.000 casos aleatórios), a monotonicidade de m_t(r) e a desigualdade U ≥ m_{w_r(U)}(r) (r ∈ {5,7,11,13}, todos os primos U < 20000), a cota (4.2) do Passo 1 da Prop. 4.1 (5.000 casos aleatórios), e o passo de denominador do Lema 5.6 (1.000 casos) — foram conferidos por força bruta em script descartável (`/tmp/sanity_etapa0.py`). Todos passaram.

---

## 1. Lema 3.5 (lema do índice)

### (a) Enunciado (como entendido)

Seja N um amigo de 10 pertencente a um nó, com s ≥ 1 desconhecidos U_1 < … < U_s, e seja I_C = ∏_{p∈C} I(p^{a_p}) a contribuição verdadeira dos primos conhecidos. Então:

(a) ∏_{i=1}^s sup(U_i) > (9/5)/I_C ≥ R, onde R = (9/5)/p_sup.

(b) Sejam j ≥ 1 e inteiros 2 ≤ V_1 ≤ … ≤ V_j com ∏_{i=1}^j sup(V_i) > ρ, onde 1 < ρ ≤ 2. Então V_1 < 1 + 2j/(ρ−1).

### (b) Prova própria

(a) Por (3.2) (a equação do produto partida em conhecidos/desconhecidos), 9/5 = I_C · ∏_{i=1}^s I(U_i^{a_i}). Pelo Lema 2.1(iii), cada fator satisfaz I(U_i^{a_i}) < sup(U_i), e todos os fatores são positivos; o produto de desigualdades estritas entre positivos é estrito, logo ∏ I(U_i^{a_i}) < ∏ sup(U_i). Dividindo por I_C > 0: (9/5)/I_C < ∏ sup(U_i). A segunda desigualdade é o Lema 3.2 (I_C ≤ p_sup): inverter dá 1/I_C ≥ 1/p_sup, logo (9/5)/I_C ≥ (9/5)/p_sup = R.

(b) Como sup é estritamente decrescente (Lema 2.1(iv)) e V_1 é o menor dos V_i, cada fator sup(V_i) ≤ sup(V_1). Logo ρ < ∏ sup(V_i) ≤ sup(V_1)^j, e extraindo a raiz j-ésima (que preserva desigualdade estrita entre positivos): sup(V_1) > ρ^{1/j}.

Ponho t = ρ^{1/j} > 1. Então sup(V_1) = 1 + 1/(V_1 − 1) > t, isto é, 1/(V_1 − 1) > t − 1 > 0, logo V_1 − 1 < 1/(t − 1). Resta majorar 1/(t−1) por 2j/(ρ−1), ou seja, mostrar t − 1 > (ρ−1)/(2j).

Ora, ρ − 1 = t^j − 1 = (t − 1)·S, onde S = 1 + t + … + t^{j−1} é a soma geométrica. Como 1 < t (pois ρ > 1) e t^j = ρ ≤ 2, cada parcela satisfaz t^k ≤ t^{j−1} = (t^j)^{(j−1)/j} = ρ^{(j−1)/j} ≤ 2^{(j−1)/j} < 2 (a última desigualdade é estrita porque (j−1)/j < 1). São j parcelas, cada uma < 2, logo S < 2j. Portanto ρ − 1 = (t−1)·S < 2j(t−1), isto é, t − 1 > (ρ−1)/(2j) > 0. Combinando: V_1 − 1 < 1/(t−1) < 2j/(ρ−1). ∎

(Observação: esta prova evita a rota exp/log do artigo; a constante 2j vem da majoração uniforme das j parcelas da soma geométrica por 2, que é exatamente onde entra ρ ≤ 2.)

### (c) Onde a prova poderia falhar

- (a) A desigualdade estrita ∏ sup(U_i) > (9/5)/I_C exige s ≥ 1: com s = 0 o produto é vazio (= 1) e (9/5)/I_C = 1 (pois então I_C = 9/5 por (3.2)), de modo que a desigualdade estrita é FALSA como escrita. O enunciado do artigo não explicita s ≥ 1. Em todas as aplicações s ≥ 1, mas o enunciado, lido literalmente, precisa de "s ≥ 1" ou de "≥" na primeira desigualdade.
- (b) A hipótese ρ ≤ 2 é essencial para a constante 2j: sem ela, a majoração correta seria V_1 < 1 + j·ρ^{(j−1)/j}/(ρ−1). Em uso, ρ = R ≤ 45/31 < 2 pelo Lema 3.2, então a hipótese está sempre satisfeita quando (b) é aplicado via (a).
- (b) Precisa V_i ≥ 2 (para sup estar definido e ser decrescente) e da ordenação V_1 ≤ … ≤ V_j (para majorar cada fator por sup(V_1)). Os V_i não precisam ser primos — basta serem inteiros ≥ 2.
- A passagem "produto de desigualdades estritas é estrito" exige todos os fatores positivos — vale, pois I(p^a) > 1 e sup > 1.

### (d) Veredito: PROVADO

Com a ressalva de que (a) exige s ≥ 1 para a desigualdade estrita (ou "≥" em s = 0). Lacuna apenas de enunciado, sem impacto nas aplicações: o Lema 3.5 é usado sempre com s ≥ 1, e a Observação 3.6 (U_1 < 1 + 2s/δ) segue de (a)+(b) com ρ = R, j = s.

---

## 2. Lema 5.5 (regra hi)

Contexto: §5, nó com s ≥ 1 e p_sup < 9/5; κ = h significa U_1 ≤ h (h inteiro).

### (a) Enunciado

Seja 𝓝 um nó com a restrição κ = h.

(i) Todo amigo pertencente a 𝓝 satisfaz p_min·I(h²) ≤ 9/5, com desigualdade estrita se s ≥ 2. Em consequência, 𝓝 é vazio se p_min·I(h²) > 9/5, ou se p_min·I(h²) = 9/5 e s ≥ 2, ou se h ≤ ℓ.

(ii) Suponha que uma regra fixe ("pin") um conjunto P de primos desconhecidos. Se nenhum primo de P é ≤ h, o filho pode manter a restrição κ = h. Se além disso P contém todos os s desconhecidos, o filho é vazio.

### (b) Prova própria

(i) Seja N um amigo no nó, U_1 seu menor desconhecido, a_1 seu expoente. Pelo Teorema W, a_1 ≥ 2 é par. Como U_1 ≤ h (restrição): primeiro, I(U_1^{a_1}) ≥ I(U_1²), pois I(p^a) é estritamente crescente em a (Lema 2.1(iii)) e a_1 ≥ 2; segundo, I(U_1²) ≥ I(h²), pois I(x²) = 1 + 1/x + 1/x² é estritamente decrescente em x > 0 (Lema 2.1(iv)) e U_1 ≤ h. Logo I(U_1^{a_1}) ≥ I(h²).

Por (3.2): 9/5 = I_C · I(U_1^{a_1}) · ∏_{i≥2} I(U_i^{a_i}) ≥ p_min · I(h²) · ∏_{i≥2} I(U_i^{a_i}), usando I_C ≥ p_min (Lema 3.2). Cada fator I(U_i^{a_i}) > 1, logo o produto sobre i ≥ 2 vale 1 se s = 1 (produto vazio) e é > 1 se s ≥ 2. Donde 9/5 ≥ p_min·I(h²), estrito se s ≥ 2.

As conclusões de vacuidade seguem: se p_min·I(h²) > 9/5, contradição direta; se p_min·I(h²) = 9/5 e s ≥ 2, contradição com a desigualdade estrita; se h ≤ ℓ, então U_1 ≤ h ≤ ℓ contradiz o invariante do nó (todo desconhecido é > ℓ).

(ii) Primeira frase: os primos de P são primos de S \ C, logo cada um é um dos U_i e portanto ≥ U_1. Se nenhum primo de P é ≤ h, então em particular U_1 ∉ P (pois U_1 ≤ h): U_1 continua desconhecido no filho, e continua sendo o menor dos desconhecidos restantes (todos ≥ U_1). Logo a restrição U_1 ≤ h continua valendo no filho.

[Segunda frase: ver (c) e (d) — não provada como escrita.]

### (c) Onde a prova poderia falhar

- (i) O caso de igualdade com s = 1 NÃO é vazio — e o lema corretamente não o mata: se p_min·I(h²) = 9/5 e s = 1, a cadeia de desigualdades força igualdade em toda parte: I_C = p_min, I(U_1^{a_1}) = I(h²), o que (pela monotonicidade estrita em a e em x) força a_1 = 2 e U_1 = h. Ou seja, pode existir amigo com U_1 = h, a_1 = 2. A condição "s ≥ 2" no caso de igualdade é, portanto, exata e indispensável — um implementador que matasse o nó também em s = 1 estaria errado.
- (i) A hipótese h ≤ ℓ mata o nó via o invariante, não via índice: mesmo que p_min·I(h²) seja pequeno, U_1 ≤ h ≤ ℓ é impossível. Os três critérios de vacuidade são independentes.
- (ii), segunda frase — o salto: a prova do artigo diz apenas "If P contains all the unknowns, then U_1 ∈ P and U_1 ≤ h, a contradiction", sem dizer com o quê há contradição. Há duas leituras:
  1. Leitura pretendida (provavelmente): as duas condições são incompatíveis — se P contém todos os desconhecidos, então U_1 ∈ P e U_1 ≤ h, o que contradiz a hipótese da primeira frase ("nenhum primo de P é ≤ h"). Nesta leitura a frase é verdadeira, mas trivial: ela só diz que não existe filho que mantenha κ = h nesse caso.
  2. Leitura literal: o filho produzido pela regra que fixa P (com s′ = 0) é vazio. Esta leitura NÃO segue das hipóteses: um filho com todos os desconhecidos fixados tem s′ = 0 e, pela semântica dos nós, é decidido pela busca exata (R2), que existe justamente para testar os vetores de expoentes — e um amigo genuíno cujos primos desconhecidos foram todos fixados pelo fecho pertenceria a esse filho. Nada nas hipóteses exclui isso. A prova dada não estabelece a vacuidade do filho; ela estabelece apenas a incompatibilidade das condições.
  O uso real do artigo (Def. 6.4) só precisa da primeira frase: quando uma regra fixa primos, o filho mantém U_1 ≤ h "enquanto nenhum primo fixado for ≤ h (Lema 5.5(ii))". Logo a lacuna não se propaga à §6 — desde que a implementação, ao fixar todos os desconhecidos, descarte a restrição e rode a busca exata (R2), e nunca mate o nó com base na segunda frase.

### (d) Veredito: LACUNA (parcial, localizada)

- (i) PROVADO, incluindo a nitidez do caso de igualdade em s = 1.
- (ii), primeira frase, PROVADO.
- (ii), segunda frase, LACUNA: como escrita ("o filho é vazio"), não provada; a prova do artigo ("a contradiction") não identifica o contraditado. O conteúdo defensável é a incompatibilidade das duas condições (leitura 1). Falta: enunciar precisamente que, se P contém todos os desconhecidos, a restrição κ = h deve ser descartada e o filho s′ = 0 decidido por busca exata (R2) — não morto. Risco de implementação: ler a frase literalmente e matar o nó seria incorreto (não-correto em princípio).

---

## 3. Lema 5.6 (ramo (c) com s = 2)

### (a) Enunciado

Seja s = 2 e suponha que todos os desconhecidos excedem B_min (isto é, estamos no ramo (c) da Regra 5.4), num nó com p_sup < 9/5. Escreva R = n/m em termos mínimos (R = (9/5)/p_sup = 1 + δ, δ > 0). Então U_1 < 1 + 4/δ =: L_1 e U_2 < 1 + m·U_1 ≤ 1 + m·L_1.

### (b) Prova própria

A cota de U_1 é o Lema 3.5(b) com j = 2, ρ = R, aplicado via a parte (a): sup(U_1)·sup(U_2) > R, com 1 < R ≤ 45/31 < 2 (Lema 3.2), logo U_1 < 1 + 2·2/(R−1) = 1 + 4/δ.

Para U_2: como U_1 > B_min e B_min é por definição o maior inteiro U ≥ 2 com p_sup·sup(U) ≥ 9/5, vale p_sup·sup(U_1) < 9/5, isto é, sup(U_1) < R. Ponho ρ_2 = R/sup(U_1) > 1. Pelo Lema 3.5(a), sup(U_1)·sup(U_2) > R, logo sup(U_2) > ρ_2. Agora ρ_2 = (n/m)·((U_1−1)/U_1) = n(U_1−1)/(m·U_1) é uma fração > 1 com denominador inteiro m·U_1, portanto pelo Lema 2.6, ρ_2 − 1 ≥ 1/(m·U_1). Mas sup(U_2) > ρ_2 significa 1 + 1/(U_2−1) > ρ_2, isto é, 1/(U_2−1) > ρ_2 − 1 ≥ 1/(m·U_1), donde U_2 − 1 < m·U_1, ou seja, U_2 < 1 + m·U_1. Como U_1 < L_1 e m > 0, segue U_2 < 1 + m·L_1 (em particular ≤). ∎

### (c) Onde a prova poderia falhar

- A hipótese p_sup < 9/5 (δ > 0) é indispensável: se p_sup ≥ 9/5, então R ≤ 1 e o conjunto que define B_min é ilimitado (p_sup·sup(U) > 9/5 para todo U) — B_min nem existe. O lema vive dentro da hipótese permanente da §5; o enunciado deveria carregá-la explicitamente.
- A estrita U_1 > B_min é o ponto que faz a prova funcionar: se U_1 = B_min, então sup(U_1) ≥ R, ρ_2 ≤ 1, e não há cota para U_2. É exatamente por isso que os casos U_1 ≤ B_min são tratados pelos ramos (a)/(b) e o ramo (c) é U_1 > B_min. Um erro de fronteira aqui (usar ≥ no lugar de >) destruiria a cota de U_2.
- "R em termos mínimos" importa para a força da cota, não para a validade: o Lema 2.6 não exige termos mínimos; com um denominador D > m qualquer, obter-se-ia a cota mais fraca U_2 < 1 + D·U_1 — ainda correta. Os termos mínimos dão o menor denominador e portanto a cota mais forte.
- A segunda desigualdade é na verdade estrita (U_2 < 1 + m·L_1), pois U_1 < L_1; o "≤" do enunciado é só uma versão mais fraca. O programa usa a cota ainda mais fraca U_2 < 1 + 2m·L_1, o que é correto (mais fraco = seguro).

### (d) Veredito: PROVADO

Hipóteses a explicitar no enunciado: p_sup < 9/5 e U_1 > B_min estrito. Com elas, a prova é completa; a estrita em U_1 > B_min é o ponto de carga.

---

## 4. Lema 5.8 (cadeia segura, s ≥ 3)

### (a) Enunciado

Seja s ≥ 3 e defina η por 1 + η = (9/5)/(p_sup·sup(ℓ+1)^{s−1}). Se η > 0, então todo primo desconhecido de todo amigo pertencente ao nó é < 1 + 1/η.

### (b) Prova própria

Seja N um amigo no nó, com desconhecidos U_1 < … < U_s. Pelo invariante do nó, todo desconhecido é > ℓ, logo U_i ≥ ℓ+1 (inteiros) para todo i. Como sup é estritamente decrescente, sup(U_i) ≤ sup(ℓ+1) para i = 1, …, s−1.

Pelo Lema 3.5(a), ∏_{i=1}^s sup(U_i) > R. Isolando o maior desconhecido: sup(U_s) > R / ∏_{i<s} sup(U_i). O denominador satisfaz ∏_{i<s} sup(U_i) ≤ sup(ℓ+1)^{s−1}, logo R/∏_{i<s} sup(U_i) ≥ R/sup(ℓ+1)^{s−1} = 1 + η. Portanto sup(U_s) > 1 + η, isto é, 1 + 1/(U_s − 1) > 1 + η, donde 1/(U_s − 1) > η > 0 e U_s − 1 < 1/η, ou seja, U_s < 1 + 1/η. Como U_i ≤ U_s para todo i, todos os desconhecidos são < 1 + 1/η. ∎

### (c) Onde a prova poderia falhar

- A hipótese η > 0 é o ponto de carga: se η ≤ 0, isto é, p_sup·sup(ℓ+1)^{s−1} ≥ 9/5, a conclusão é falsa em geral (nenhuma cota). O lema a condiciona corretamente; o uso (definir T_safe como o menor ℓ com η > 0 e cortar o ramo (c) em U_1 ≤ T_safe versus ℓ := T_safe) depende de η crescer com ℓ — o que vale porque sup(ℓ+1) decresce com ℓ.
- A hipótese s ≥ 3 é de escopo, não de validade: a prova acima funciona para qualquer s ≥ 2 (e para s = 1 reduz-se ao Lema 3.5(b) com j = 1). Para s = 2 o artigo usa o Lema 5.6, que dá cotas melhores; nada de errado em enunciar s ≥ 3, mas a prova não precisa dela.
- A cota é estrita (U_s < 1 + 1/η), e a implementação deve respeitá-la na direção segura: como teto inteiro, ⌊1 + 1/η⌋ é sempre seguro — se 1/η é inteiro, o teto verdadeiro é 1/η e ⌊1+1/η⌋ = 1/η + 1 admite um candidato a mais (seguro, só menos eficiente); se 1/η não é inteiro, ⌊1+1/η⌋ é exatamente o máximo. O erro perigoso seria o oposto (um teto menor que o verdadeiro).
- A prova usa o invariante para TODOS os desconhecidos (U_i > ℓ), não só para U_1 — correto pela definição de nó.
- Ordem de grandeza (não necessária à prova): η > 0 ⟺ (1+1/ℓ)^{s−1} < 1+δ; por Bernoulli, (1+1/ℓ)^{s−1} ≥ 1+(s−1)/ℓ, logo T_safe ≳ (s−1)/δ — o "cerca de (s−1)/δ" do artigo.

### (d) Veredito: PROVADO

Com η > 0 explícito. A cota prende o maior desconhecido U_s, e portanto todos.

---

## 5. Proposição 4.1 (teto de expoente, generalizada por desconhecido)

### (a) Enunciado (generalizado, como entendido)

Seja r ∈ C um primo livre (logo r ≥ 5 é ímpar) e sejam L_1, …, L_s inteiros com L_i ≥ 2 (ver (c)). Sejam P = C ∪ {3}; para j ≥ 1, W_j = #{t ∈ P, t ≠ r : t ≡ 1 (mod r^j)} e, para q ∈ C, W_j^{(q)} o mesmo com q excluído; λ(W, c) = max{v ≥ 0 : W_j + c ≥ v − j + 1 para todo 1 ≤ j ≤ v}; para x coprimo com r, w_r(x) = v_r(x^{r−1} − 1) ≥ 1; m_t(r) = min{ y^{r^{t−1}} mod r^t : 2 ≤ y ≤ r−1 } e ω_r(L) = max{t ≥ 1 : m_t(r) ≤ L}; c_5 = 1 e c_r = 0 para r ≠ 5. Para q ∈ C livre, q ≠ r, seja λ_q = min(λ(W^{(q)}, s), ⌊log_r(M(q)+1)⌋) — o segundo termo só se q tem teto superior M(q) — e

β(q) = λ_q, se q ≡ 1 (mod r); w_r(q) + λ_q, se q ≢ 1 (mod r) e ord_r(q) é ímpar; 0, se ord_r(q) é par.

Ponha A = c_r + Σ_{q∈C fixo} v_r(σ(q^{F(q)})) + Σ_{q∈C livre, q≠r} β(q) + Σ_{i=1}^s (ω_r(L_i) + λ(W, s−1)).

Então todo amigo pertencente ao nó com U_i ≤ L_i (1 ≤ i ≤ s) satisfaz a_r ≤ A. O teto vale amigo por amigo; não se exige que todo amigo do nó satisfaça U_i ≤ L_i.

(A novidade em relação a Thackeray é o Passo 3 aplicado a cada desconhecido separadamente, com seu próprio L_i, onde [2] usa um único teto para todos.)

### (b) Prova própria

Ferramenta clássica usada (LTE). Se r é primo ímpar, r | x−1, r ∤ x, então v_r(x^n − 1) = v_r(x−1) + v_r(n). (Prova padrão pelo binômio: escrevendo n = r^k·m com r ∤ m, o caso m segue de x^m − 1 = (x−1)·S com S ≡ m ≢ 0 (mod r); o caso r^k segue por indução de x^r − 1 = (x−1)·Σ_{j<r} x^j, onde a soma vale r mais um múltiplo de r² — logo tem valoração exatamente 1. É a Prop. 4 de [2].)

Passo 0 — a identidade de valoração. Pelo Lema 2.2, v_r(σ(N)) = a_r − c_r. Como σ é multiplicativa, σ(N) = ∏_{q∈S} σ(q^{a_q}), e σ(r^{a_r}) = 1 + r + … + r^{a_r} ≡ 1 (mod r), logo v_r(σ(r^{a_r})) = 0. Portanto

a_r = c_r + Σ_{q∈S, q≠r} v_r(σ(q^{a_q})).

Basta majorar cada parcela: a de q ∈ C fixo é exata; a de q ∈ C livre, q ≠ r, por β(q) (Passos 1–2); a de cada desconhecido U_i por ω_r(L_i) + λ(W, s−1) (Passos 1–3).

Passo 1 — uma parcela. Sejam q ≠ r primo e a ≥ 2 par; ponha e = ord_r(q). Como σ(q^a) = (q^{a+1}−1)/(q−1):
- Se q ≡ 1 (mod r) (e = 1): por LTE, v_r(q^{a+1}−1) = v_r(q−1) + v_r(a+1), logo v_r(σ(q^a)) = v_r(a+1).
- Se e > 1 e e | a+1: por LTE com x = q^e, v_r(q^{a+1}−1) = v_r(q^e−1) + v_r((a+1)/e); e | r−1, logo v_r(e) = 0 e v_r((a+1)/e) = v_r(a+1); e v_r(q−1) = 0. Logo v_r(σ(q^a)) = v_r(q^e−1) + v_r(a+1) = w_r(q) + v_r(a+1), onde a última igualdade usa que w_r(q) = v_r(q^{r−1}−1) = v_r(q^e−1) (de novo LTE, pois (r−1)/e é coprimo com r).
- Se e > 1 e e ∤ a+1: então r ∤ q^{a+1}−1 e v_r(σ(q^a)) = 0.
Como a é par (Teorema W), a+1 é ímpar, logo um e par nunca divide a+1: primos de ordem par contribuem 0. Em todos os casos,

v_r(σ(q^a)) ≤ ε(q)·w_r(q) + v_r(a+1), com ε(q) = 1 se q ≢ 1 (mod r) e e ímpar, 0 caso contrário.

Passo 2 — os níveis v_r(a+1). Sejam q ∈ S, q ≠ r, e j = v_r(a_q+1). Para 1 ≤ i ≤ j, r^i | a_q+1, logo Φ_{r^i}(q) | σ(q^{a_q}) por (2.3). Pelo Lema 2.4, Φ_{r^i}(q) tem um fator primo primitivo t_i com ord_{t_i}(q) = r^i; em particular t_i ≡ 1 (mod r^i). Os t_i são distintos (a ordem determina i), nenhum é q (t_i | q^{r^i}−1) nem r (t_i ≥ r^i+1 > r), e cada um divide σ(N), logo está em S ∪ {3} pelo Lema 2.2 — na verdade em S, pois t_i ≡ 1 (mod r^i) com r^i ≥ 5 dá t_i ≥ 6 ≠ 3.

Fixe i ≤ j. Os j−i+1 primos t_i, …, t_j são todos ≡ 1 (mod r^i). Os conhecidos entre eles estão em C \ {q, r} (não podem ser q nem r), logo são no máximo W_i^{(q)} — a contagem que exclui q é a correta quando q ∈ C e q ≡ 1 (mod r^i); se q ∉ C, W_i^{(q)} = W_i. Os demais são primos desconhecidos distintos de q: no máximo s deles se q é conhecido, no máximo s−1 se q é ele próprio desconhecido. Logo j − i + 1 ≤ W_i^{(q)} + c para todo i ≤ j, com c = s (q conhecido) ou c = s−1 (q desconhecido). Isto é exatamente a condição de viabilidade de v = j na definição de λ, e viabilidade é monótona em v; portanto j ≤ λ(W^{(q)}, s) se q ∈ C e j ≤ λ(W, s−1) se q é desconhecido. Para q livre conhecido com teto M(q), ainda r^j ≤ a_q+1 ≤ M(q)+1, logo j ≤ ⌊log_r(M(q)+1)⌋. Combinando com o Passo 1, obtém-se v_r(σ(q^{a_q})) ≤ β(q) para q ∈ C livre, e v_r(a_i+1) ≤ λ(W, s−1) para cada desconhecido.

Passo 3 — o termo de Wieferich de um desconhecido. Seja U desconhecido com U ≤ L e ponha t = w_r(U) = v_r(U^{r−1}−1) ≥ 1. Se ε(U) = 0, não há termo w_r a majorar (o Passo 2 já dá a cota) e ω_r(L) ≥ 1 é folga. Suponha ε(U) = 1, logo U ≢ 1 (mod r). Então U^{r−1} ≡ 1 (mod r^t).

Afirmação: a congruência x^{r−1} ≡ 1 (mod r^t) tem exatamente r−1 soluções módulo r^t, uma em cada classe não-nula módulo r, a saber y^{r^{t−1}} mod r^t para 1 ≤ y ≤ r−1. (O grupo (Z/r^t)× é cíclico de ordem r^{t−1}(r−1); a equação x^{r−1} = 1 tem exatamente mdc(r−1, r^{t−1}(r−1)) = r−1 soluções, que se projetam injetivamente em (Z/r)×; e y^{r^{t−1}} é solução na classe y, pois (y^{r^{t−1}})^{r−1} = y^{φ(r^t)} ≡ 1 e y^{r^{t−1}} ≡ y (mod r). É o Lema 8 de [2].)

Como U ≢ 1 (mod r), U mod r é um y ∈ {2, …, r−1}, e U ≡ y^{r^{t−1}} (mod r^t). Escrevendo R = y^{r^{t−1}} mod r^t ∈ [0, r^t) — com R ≥ 2, pois R ≡ y (mod r) e R é coprimo com r — e sendo U um inteiro positivo nessa classe, U ≥ R ≥ m_t(r) (o mínimo sobre y ≥ 2). Logo m_t(r) ≤ U ≤ L.

A sequência m_t(r) é não-decrescente em t: a solução s_{t+1}(y) módulo r^{t+1} reduz-se módulo r^t à única solução s_t(y) na mesma classe y (mod r), logo s_{t+1}(y) = s_t(y) + k·r^t com k ≥ 0, e o mínimo sobre y só pode crescer. Portanto t ≤ ω_r(L) = max{t′ ≥ 1 : m_{t′}(r) ≤ L} — pois m_{t′}(r) ≤ m_t(r) ≤ L para todo t′ ≤ t.

Montagem. Substituindo em a_r = c_r + Σ v_r(σ(q^{a_q})): os fixos entram exatos, cada livre q ≠ r entra com β(q), cada desconhecido U_i entra com ε(U_i)·w_r(U_i) + v_r(a_i+1) ≤ ω_r(L_i) + λ(W, s−1). Somando, a_r ≤ A. ∎

### (c) Onde a prova poderia falhar — e onde entra a correção de Thackeray

Onde entra a hipótese de Thackeray (verificação no original). Li o Cor. 6 de [2] no texto original (arXiv:2310.15900v2). A hipótese é, verbatim: "Suppose that each prime factor q of n such that q > r satisfies v_q(σ_{−1}(n)) = 0" — isto é, para os fatores primos q > r de n. E o passo da prova que usa a hipótese é: "so by Proposition 5, σ(q^{v_q(n)}) has at least b different prime factors q_{r^i} such that … o_{q_{r^i}}(q) = r^i, so r^i | q_{r^i} − 1, so q_{r^i} > r, so v_{q_{r^i}}(n) = v_{q_{r^i}}(σ(n)) > 0. Therefore, b ≤ k−1 (the b different primes q_{r^i} are among the k−1 different prime factors of n that are not r)."

O salto está na igualdade v_{q_{r^i}}(n) = v_{q_{r^i}}(σ(n)): ela é a hipótese aplicada a q_{r^i} — mas a hipótese, como enunciada, só vale para fatores primos de n, e q_{r^i} | σ(n) é tudo o que se sabe dele. Se q_{r^i} ∤ n, a hipótese nada diz, e a conclusão "q_{r^i} está entre os fatores primos de n" não segue. É uma lacuna real na prova original do Cor. 6, e a correção é exatamente a que o artigo registra (confirmada pelo próprio Thackeray, segundo o artigo): a hipótese deve valer para todo primo q > r, ou para os fatores primos q > r de σ(n). Com a hipótese corrigida, q_{r^i} | σ(n) e q_{r^i} > r dão v_{q_{r^i}}(n) = v_{q_{r^i}}(σ(n)) > 0, logo q_{r^i} | n, e a contagem fecha.

Onde ela entra na Prop. 4.1: no Passo 2, na colocação dos primos primitivos t_i em S ∪ {3}. Os t_i dividem σ(N), não necessariamente N. Para um n geral, seria preciso a hipótese corrigida (fatores primos de σ(n)) para controlá-los. Para um amigo de 10, o Lema 2.2 faz esse trabalho gratuitamente: σ(N) = 9N/5, logo todo fator primo de σ(N) está em S ∪ {3}; e como t_i > r ≥ 5, tem-se t_i ∈ S e ainda v_{t_i}(σ(N)) = v_{t_i}(N) (pois t_i ∉ {3,5}). Por isso o artigo diz que, para um amigo de 10 e r ≥ 5, as três leituras coincidem. Em resumo: na Prop. 4.1 a correção já está embutida via Lema 2.2; quem transportar o argumento para um n geral precisa da hipótese corrigida, não da original.

O que muda com L_i distintos (a generalização é nova aqui). Os L_i entram SOMENTE no Passo 3, aplicado separadamente a cada desconhecido: cada U_i contribui com seu próprio ω_r(L_i). O Passo 2 não usa nenhum teto de tamanho — conta primos (s−1 outros desconhecidos), nunca seus valores. Por isso a generalização é válida: nada no argumento acopla os L_i entre si. Os pontos perigosos são de uso, não da prova:

- Usar um único L para todos: com L = min_i L_i a cota seria INSUFICIENTE para o desconhecido de maior teto (não-correto); com L = max_i L_i seria correta, mas mais fraca. A forma correta é um ω_r(L_i) por desconhecido.
- O termo λ(W, s−1) é por desconhecido e deve ser somado s vezes (uma por U_i). Somá-lo uma única vez daria um A menor que o verdadeiro — não-correto.
- A é condicional por amigo: só vale para amigos com U_i ≤ L_i para todo i. Aplicar A (por exemplo, para ramificar o expoente de r com teto A) a um amigo que viole algum U_i ≤ L_i seria não-correto. É exatamente por isso que, na Regra 6.5, o filho de cauda (a_r > A) carrega a restrição de saturação: os amigos saturados, que podem violar os L_i, vão para a cauda, não são mortos.
- Hipóteses formais a explicitar: L_i ≥ 2 (senão ω_r(L_i) é o máximo de um conjunto vazio — indefinido; note-se que m_1(r) = 2, logo ω_r(L) ≥ 1 para L ≥ 2) e s ≥ 1 (senão λ(W, s−1) = λ(W, −1) é indefinido). Em toda aplicação, L_i ≥ U_i ≥ 5 e s ≥ 1, de modo que são formalidades sem impacto — mas o enunciado deveria carregá-las.
- r ≤ 10^6 é limite do programa (calcular m_t(r) custa tempo proporcional a r), não da prova: o teto vale para todo r livre.
- O teto não usa o teto inferior ℓ, a restrição κ, nem nenhum teto de índice do nó: usa só C, s, os expoentes fixos e os tetos M(q). Vale portanto em todo nó, para toda escolha dos L_i.

### (d) Veredito: PROVADO

A generalização por desconhecido é válida: o Passo 3 é por desconhecido e independente, e o Passo 2 conta primos, não tamanhos. A correção da hipótese do Cor. 6 de Thackeray foi verificada no texto original e localizada: ela entra no Passo 2 (colocação dos t_i), e para amigos de 10 é suprida pelo Lema 2.2. Ressalvas formais: explicitar L_i ≥ 2 e s ≥ 1 no enunciado; e guardar a condicionalidade por amigo (U_i ≤ L_i) no uso — o ponto perigoso da implementação.

---

## 6. Resumo dos vereditos e implicações para a Etapa 0

| Item | Veredito | Nota |
|---|---|---|
| Lema 3.5 (índice) | PROVADO | (a) exige s ≥ 1 para a desigualdade estrita; sem impacto nas aplicações. Prova própria via soma geométrica (não exp/log). |
| Lema 5.5 (hi) | LACUNA (parcial) | (i) e (ii)-1ª frase provados; (ii)-2ª frase ("o filho é vazio") não provada como escrita — leitura defensável é a incompatibilidade das condições. Implementação: descartar κ e rodar R2; nunca matar o nó por essa frase. |
| Lema 5.6 (s = 2, ramo (c)) | PROVADO | Explicitar p_sup < 9/5 e U_1 > B_min estrito (ponto de carga). |
| Lema 5.8 (cadeia segura) | PROVADO | η > 0 é o ponto de carga; s ≥ 3 é escopo (a prova vale para s ≥ 2). |
| Prop. 4.1 (teto, L_i por desconhecido) | PROVADO | Generalização válida; correção de Thackeray verificada no original e localizada no Passo 2; explicitar L_i ≥ 2, s ≥ 1; A é condicional por amigo. |

Implicações para a Etapa 0:

1. Quatro dos cinco itens deste bloco estão provados com provas próprias; o quinto (Lema 5.5) tem uma lacuna localizada numa única frase, que não se propaga à §6 porque o uso real (Def. 6.4) só precisa da primeira frase de (ii). A lacuna deve ser registrada e a regra de implementação ("descartar κ, rodar R2") anotada para o passo adversarial (0.4) e para a Etapa 1.
2. A generalização da Prop. 4.1 com L_i por desconhecido — o ponto que o plano marca como "o ponto perigoso" — está provada, com os perigos de uso identificados: um único L = min seria não-correto; o termo λ(W, s−1) soma-se s vezes; A só vale para amigos com U_i ≤ L_i (a cauda da Regra 6.5 é o mecanismo que protege isso).
3. Faltam, para fechar o item 0.1 do plano: Lema 6.3, Lema 6.7, Lema 6.10/Regra 6.11/Lema 6.12 — fora do escopo desta entrega.
4. Nada aqui depende de código do Fifka; as provas são independentes do texto do artigo (passos próprios) e as checagens numéricas de apoio passaram.
