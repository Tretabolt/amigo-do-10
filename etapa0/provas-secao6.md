# Provas próprias — Seção 6 de Fifka (arXiv:2611.28126)

**Etapa 0 da reprodução independente de ω(N) ≥ 11 — fundações, maquinaria da banda.**
Data: 2026-12-01. Autor da re-derivação: subagente (Etapa 0).

**Fontes lidas antes de escrever:** texto integral do preprint v1
(`~/workspace/fifka-reproducao/etapa0/fifka-paper.txt`, 19 páginas),
`~/workspace/your_files/plano-reproducao-fifka.md` (§§1–3),
`~/workspace/solitary10/literature/note_2611.28126.md`.
**Não** foi baixado, lido ou rodado código do Fifka; **não** foi escrito código de
busca/certificador; nada em `~/workspace/solitary10` foi modificado. As únicas
contas feitas por máquina foram verificações de aritmética exata com `Fraction`/
`sympy` (números da Prop. 7.1, a identidade `sup(U) − I(U²) = 1/(U²(U−1))`,
a largura da janela do item 1 e o teto `d < 10⁵` do §7) — aritmética de
conferência, não código do artigo.

**Método.** Cada lema abaixo é enunciado com as hipóteses explícitas como eu
as entendi, provado com meus próprios passos (não é paráfrase do esboço do
artigo: onde o artigo pula um passo, eu o preencho; onde há ambiguidade, eu a
marco), seguido de uma seção "onde pode falhar" e de um veredito
**PROVADO / LACUNA / FALSO**.

## 0. Notação e preliminares que uso (verificadas aqui, não tomadas do artigo)

Um amigo `N` de 10 satisfaz `σ(N)/N = 9/5`, `N ≠ 10`. Pelo Teorema W (Ward),
`N` é ímpar, quadrado perfeito, `3 ∤ N`, menor primo 5, todos os expoentes
`a_p` pares e `≥ 2`. `I(n) = σ(n)/n`; `I(p^a) = (p^{a+1}−1)/(p^a(p−1))`,
estritamente crescente em `a`, com limite `sup(p) = p/(p−1)`. Um nó é
`N = (C, s, ℓ, F, m, M, κ)`: primos conhecidos `C`, `s` desconhecidos
`U_1 < … < U_s` (todos `> ℓ`), expoentes fixos `F`, pisos `m(p)` e tetos `M(p)`
para os livres. Para `p ∈ C`, `I_p` é `I(p^{F(p)})` se fixo, `I(p^{M(p)})` se
livre com teto, `sup(p)` se livre sem teto; `I(p^{a_p})` é o piso (`a_p = F(p)`
ou `m(p)`). Então

```
p_min = ∏_{p∈C} I(p^{a_p}),   p_sup = ∏_{p∈C} I_p,
R = (9/5)/p_sup,   δ = R − 1,   I_C = ∏_{p∈C} I(p^{a_p})  (contribuição verdadeira).
```

Uso como estabelecidos (e re-verifiquei os dois de que tudo depende):

- **Lema 2.6 (denominador).** Se `x = A/D > 1` com `A, D` inteiros, `D ≥ 1`,
  então `x ≥ 1 + 1/D`. Prova: `A > D` implica `A ≥ D+1`. Não exige fração em
  termos mínimos — qualquer denominador serve; termos mínimos só apertam.
- **`R ≤ 45/31 < 2`.** Como `5 ∈ C` com expoente `≥ 2`,
  `p_sup ≥ I(5²) = 31/25`, logo `R = (9/5)/p_sup ≤ (9/5)/(31/25) = 45/31`.
- **Lema 3.5(b) (teto do menor desconhecido).** Se `2 ≤ V_1 ≤ … ≤ V_j` e
  `∏ sup(V_i) > ρ` com `1 < ρ ≤ 2`, então `V_1 < 1 + 2j/(ρ−1)`. Re-verificação
  minha: `sup` decrescente dá `sup(V_1)^j ≥ ∏ sup(V_i) > ρ`; com
  `x = 1/(V_1−1)`, `sup(V_1) = 1+x`, e `(1+x)^j ≤ e^{jx}`, vem `jx > ln ρ`;
  `ln ρ ≥ 1 − 1/ρ = (ρ−1)/ρ ≥ (ρ−1)/2` (aqui entra `ρ ≤ 2`); logo
  `V_1 − 1 = 1/x < 2j/(ρ−1)`. A hipótese `ρ ≤ 2` é usada de verdade (no passo
  `(ρ−1)/ρ ≥ (ρ−1)/2`); sem ela o lema é falso na forma enunciada.
- **Lema 3.5(a).** Para um amigo no nó, `∏_{i=1}^s sup(U_i) > 9/5/I_C ≥ R`,
  pois `I(U_i^{a_i}) < sup(U_i)` e `I_C ≤ p_sup`.

Uma regra é **correta** se todo amigo no nó pertence a um dos filhos
(Def. 3.3 do artigo).

---

## 1. Aprofundamento (§6.2) — por que τ = 1/(n_f·T³), e de onde sai o 3

### (a) Enunciado como eu o entendi

**Hipóteses.** Nó com `s ≥ 2`, `p_sup < 9/5`. Seja `δ = R − 1`,
`T = ⌊1 + 2s/δ⌋` (logo `U_1 ≤ T` pelo Lema 3.5(b) — ver base do item 2), e
se o nó carrega `κ = h` com `h < T`, tome `T = h` (também teto de `U_1`).
Seja `n_f` o número de primos livres em `C` e `τ = 1/(n_f·T³)`.
Ramificam-se os expoentes livres (cada passo é a Regra R7) até que todo primo
livre satisfaça `I_p / I(p^{a_p}) − 1 ≤ τ`.

**Tese (minha formulação).** Depois do aprofundamento:

1. `p_sup / p_min − 1 ≤ e^{T⁻³} − 1 ≤ 2·T⁻³` (para `T ≥ 1`): `p_min` e
   `p_sup` concordam a menos de ordem `T⁻³` relativa.
2. Com `p* = ∏ x_p` (ver §6.3: `x_p ≥ I_p`, e `x_p/I_p ≤ 1+τ` para todo `p`),
   `R* = (9/5)/p*`, `δ* = R* − 1`, vale `0 ≤ δ − δ* ≤ (45/31)·2·T⁻³ < 3·T⁻³`.
3. O déficit verdadeiro de um amigo no nó,
   `δ_verd = (9/5)/I_C − 1` com `I_C ∈ [p_min, p_sup]`, satisfaz
   `δ ≤ δ_verd ≤ δ + 3·T⁻³`. Ou seja: `δ`, `δ*` e `δ_verd` concordam até
   termos de ordem `T⁻³` — é isto "concordarem na terceira casa"
   (terceira ordem em `1/T`, não terceira casa decimal).
4. O expoente 3 é necessário e suficiente: com `τ ∼ T⁻²` a janela de `U_2`
   no caso saturado teria largura `O(1)` e o teste do Lema 6.7 quase nunca
   mataria; com `τ ∼ T⁻³` a largura é `O(T⁻¹)`, e apertar mais não ajuda
   porque a largura passa a ser dominada pelo desvio intrínseco de terceira
   ordem entre `sup` e `I(·²)`.

### (b) Prova própria

**Passo 1 — o produto controla o erro relativo.** Para cada primo livre,
`1 ≤ I_p/I(p^{a_p}) ≤ 1+τ` depois do aprofundamento (o lado esquerdo porque
`I(p^{a_p}) ≤ I_p`; o direito é a condição imposta). Primos fixos têm razão
exatamente 1. Logo

```
p_sup/p_min = ∏_{p livre} I_p/I(p^{a_p}) ≤ (1+τ)^{n_f} ≤ e^{n_f·τ} = e^{T⁻³},
```

usando `(1+τ)^{n_f} ≤ e^{n_f τ}`. Para `0 ≤ x ≤ 1`, `e^x ≤ 1+2x` (a função
`1+2x−e^x` vale 0 em `x=0`, cresce até `x=ln 2` e ainda vale `3−e > 0` em
`x=1`), e `T⁻³ ≤ 1`, logo `p_sup/p_min − 1 ≤ 2·T⁻³`. É aqui que entra o
fator `1/n_f` em `τ`: o erro se multiplica por `n_f` fatores, então cada
fator precisa de `τ = T⁻³/n_f` para o total ficar `T⁻³`. Sem o `1/n_f` o
total seria `n_f·T⁻³`, ainda `O(T⁻³)` mas com constante `n_f` — o artigo
escolhe a normalização que deixa o total exatamente `T⁻³`.

O mesmo vale para `p*/p_sup`: para cada `p`, ou `x_p = I_p` (razão 1) ou
`x_p = sup(p)` com `sup(p)/I_p − 1 ≤ τ` (razão `≤ 1+τ`, pela regra de escolha
de `x_p` do §6.3). Logo `p*/p_sup ≤ (1+τ)^{n_f} ≤ e^{T⁻³}` também.

**Passo 2 — os déficits concordam.** Como `p* ≥ p_sup`, `R* ≤ R` e
`δ* ≤ δ`. E

```
δ − δ* = R − R* = (9/5)(1/p_sup − 1/p*) = R·(1 − p_sup/p*)
       ≤ R·(p*/p_sup − 1) ≤ (45/31)·2·T⁻³ < 3·T⁻³.
```

Para o déficit verdadeiro: `I_C ∈ [p_min, p_sup]`, logo
`δ_verd = (9/5)/I_C − 1 ∈ [δ, (9/5)/p_min − 1]` e

```
(9/5)/p_min − 1 − δ = R·(p_sup/p_min − 1) < 3·T⁻³.
```

Isto prova (1)–(3). Note que o aprofundamento é correto para **qualquer**
`τ` (cada passo é R7, uma partição dos valores do expoente); `τ` só regula
o efeito. E o processo termina: `I(p^a) ↑ sup(p) ≥ I_p` quando `a → ∞`
(ou `→ I_p` quando `a → M(p)`), logo a razão `I_p/I(p^{a_p}) ↓` até um
limite `≤ 1`, e cruza `1+τ` em `a` finito.

**Passo 3 — de onde sai o 3 (a janela de U₂).** No caso saturado com `s = 3`,
o teto de `U_2` vem da restrição, o piso vem da equação. Escrevo os dois
limites exatos e os expando. Seja `ε = 1/q`, `u = 1/(q−1) = ε+ε²+…`, e
`η = p_sup/p_min − 1 = O(T⁻³)` (passo 1).

- Teto (restrição `sup(q)·sup(U_2) ≥ R* = 1+δ*`): pondo
  `ρ = R*/sup(q) = (1+δ*)/(1+u)`, vem `U_2 ≤ H* := ρ/(ρ−1) = (1+δ*)/(δ*−u)`.
- Piso (equação `9/5 = I_C·I(q^{a_1})·I(U_2^{a_2})·I(U_3^{a_3}) > p_min·I(q²)·I(U_2²)`):
  pondo `K = (9/5)/(p_min·I(q²))` e `κ = K−1`, vem `1/U_2 + 1/U_2² < κ`,
  isto é, `U_2 > L*`, onde `L*` resolve `1/L* + 1/L*² = κ`.

O teste do Lema 6.7 mata o filho exatamente quando a janela `(L*, H*]`
não contém inteiro, isto é, quando `H* − L*` é pequena. Expansão:

```
κ = (1+δ)(1+η)/I(q²) − 1,   I(q²) = 1+ε+ε².
```

O ponto crucial é que `1/I(q²) = 1 − ε + O(ε³)`: de fato
`(1+ε+ε²)(1−ε) = 1−ε³`, logo **não há termo `ε²`** em `1/I(q²)`. Assim
`κ = (δ − ε) + η − δε + O(ε³)`. E `L* = 1/κ + 1 − κ + O(κ²)`
(de `1/L* = κ − κ² + O(κ³)`). Por outro lado
`H* = 1/(δ*−u) + δ*/(δ*−u)` com `δ*−u = δ* − ε − ε² + O(ε³)`. Logo

```
H* − L* = [1/(δ*−u) − 1/κ] + [δ*/(δ*−u) − 1 + κ] + O(κ²).
```

Os termos de segunda ordem **cancelam**: no primeiro colchete, o numerador
`κ − (δ*−u) = (δ−δ*) + η − δε + ε² + O(ε³)` contribui
`(−δε+ε²)/(δ−ε)² = −ε/(δ−ε)`, enquanto o segundo colchete contribui
`u/(δ*−u) ≈ +ε/(δ−ε)`; a soma dos dois é o que resta de segunda ordem, e
ela se anula. O que sobra é

```
H* − L* ≈ [(δ − δ*) + η + O(T⁻³)] / (δ − ε)².
```

No regime em que o teste morde, `δ − ε = δ − 1/q` é de ordem `1/T`
(`q` na banda é de ordem `T`, `δ` é de ordem `1/T`), logo o denominador é
`∼ T⁻²` e a largura é `∼ [(δ−δ*) + O(T⁻³)]·T²`. Portanto:

- com aprofundamento, `δ−δ* = O(T⁻³)` e `η = O(T⁻³)`: largura `∼ T⁻¹ ≪ 1`
  — a janela quase nunca contém um inteiro, o teste mata quase todo `q`;
- com `τ ∼ T⁻²` (logo `δ−δ* ∼ T⁻²`): largura `∼ T⁻²·T² = O(1)` — a janela
  tipicamente contém um inteiro e o teste quase nunca mata.

O cancelamento de segunda ordem não é acidente: ele diz que, até segunda
ordem, a restrição (que usa `sup`) e a equação (que usa `I(·²)`) dizem a
mesma coisa, `1/q + 1/U_2 ≈ δ`; a primeira diferença entre elas é de
terceira ordem, porque `sup(U) − I(U²) = 1/(U²(U−1)) ∼ U⁻³` (verificado
exatamente: para `U=200`, ambos os lados valem `1/7960000`). O
aprofundamento com `τ ∼ T⁻³` coloca o erro de aproximação **na mesma ordem**
que esse desvio intrínseco; apertar mais (`T⁻⁴`, `T⁻⁵`…) não estreita a
janela, pois ela passa a ser dominada pelo termo intrínseco `∼ T⁻³`. O
expoente 3 é, portanto, o ponto exato em que o erro artificial deixa de
dominar o erro intrínseco — nem mais, nem menos.

**Ilustração numérica** (conta minha, regime `T = 200`, `δ = 0,01`, `q = 200`,
`s = 3`): `δ = δ*` dá largura `0,0100`; `δ−δ* = T⁻³` dá `0,0151`; e
`δ−δ* = T⁻²` dá `1,0304` — a janela passa de fração de inteiro para mais de
um inteiro inteiro. É a diferença entre matar quase todo `q` e quase nenhum.

No nó residual do projeto (`T ≈ 6,1·10⁸`, `n_f = 6`): `τ ≈ 7,3·10⁻²⁸`,
`δ−δ* ≲ 3·T⁻³ ≈ 1,3·10⁻²⁶`, largura da janela `∼ 10⁻⁸`.

### (c) Onde a prova poderia falhar

- **Se `n_f = 0`** (nenhum primo livre), `τ = 1/(0·T³)` não está definido.
  Nesse caso `p_min = p_sup` exatamente e o aprofundamento é vazio — a
  definição do artigo assume tacitamente `n_f ≥ 1`. Não é erro de correção
  (o enunciado "todo primo livre satisfaz…" é vacuo), mas é um caso de borda
  que uma implementação precisa tratar (pular o aprofundamento), sob pena de
  divisão por zero.
- **Se `T` fosse tomado com `h` no lugar do valor cheio sem que `h` fosse
  de fato um teto de `U_1`**, o passo 1 continuaria valendo formalmente, mas
  `δ−δ*` deixaria de medir o déficit real — o Lema 6.3 (item 2) usaria um
  `L_1` falso. A hipótese "T é um teto de U_1" precisa ser garantida pelo
  chamador (ou `⌊1+2s/δ⌋`, ou um `h` válido de uma restrição `hi`).
- **Se o aprofundamento for pulado ou encurtado** (τ maior), nada se torna
  incorreto — as regras continuam corretas — mas a janela de `U_2` alarga
  para `O(1)` e a listagem saturada explode: é perda de eficácia, não de
  correção. (É o risco 4 do plano, §1.)
- A prova do passo 3 usa que `δ − 1/q ∼ 1/T` no regime relevante. Perto do
  fundo da banda (`q` logo acima de `1/δ`) tem-se `δ − 1/q` pequeno e a
  janela larga — mas isso só ocorre para `q ∈ (1/δ, 1/δ+1]`, no máximo um
  inteiro; não afeta a conclusão global.

### (d) Veredito

**PROVADO.** O aprofundamento com `τ = 1/(n_f·T³)` faz `p_min`, `p_sup`,
`p*` concordarem a menos de `O(T⁻³)` relativo, os três déficits concordarem
a menos de `3·T⁻³`, e o expoente 3 é o necessário e suficiente para a janela
de `U_2` ter largura `O(T⁻¹)`. Ressalva de borda: `n_f = 0` precisa de
tratamento explícito na implementação.

---

## 2. Lema 6.3 — tetos do caso não saturado (o lema mais perigoso)

### (a) Enunciado como eu o entendi

**Hipóteses explícitas.**

- Nó com `s ≥ 2` desconhecidos (o uso no passo de região exige `s ≥ 3`, mas
  o lema vale para `s ≥ 2` — ver abaixo), `p_sup < 9/5`.
- Para cada `p ∈ C` foi escolhido `x_p ≥ I_p`, com `x_p/I_p ≤ 1+τ` (a escolha
  do §6.3: `x_p = sup(p)` quando `sup(p)/I_p − 1 ≤ τ`, senão `x_p = I_p`).
  `p* = ∏ x_p ≥ p_sup`, `R* = (9/5)/p* = n*/m*` em termos mínimos.
- `T` é um teto de `U_1`: `T = ⌊1 + 2s/δ⌋` ou um `h` válido com `h < T`.
- Definem-se `L_1 = T` e, para `1 ≤ t ≤ s−1`,
  `L_{t+1} = 1 + 2(s−t)·m*·∏_{i≤t} L_i`.
- Um amigo no nó é **não saturado** se `∏_{i<s} sup(U_i) < R*`.

**Tese.** Todo amigo não saturado no nó satisfaz `U_i ≤ L_i` para
`1 ≤ i ≤ s`. (A prova abaixo dá de fato `U_{t+1} < L_{t+1}`, isto é,
`U_i ≤ L_i − 1` — estritamente mais forte que o enunciado.)

### (b) Prova própria

Fixe um amigo não saturado. Observação preliminar: se existe um amigo não
saturado, então `R* > ∏_{i<s} sup(U_i) > 1`; em particular `R* > 1`, o que
legitima tudo o que segue (se `R* ≤ 1` não há amigo não saturado e o lema é
vacuo — o artigo não diz isso explicitamente, mas é preciso para o passo 1).

**Base (`t = 0`): `U_1 ≤ L_1`.** Pelo Lema 3.5(a),
`∏_{i=1}^s sup(U_i) > R`, com `1 < R ≤ 45/31 < 2`. O Lema 3.5(b) com
`j = s`, `ρ = R` dá `U_1 < 1 + 2s/δ`. Como `U_1` é inteiro,
`U_1 ≤ ⌊1 + 2s/δ⌋ = T = L_1` (se `1+2s/δ` for inteiro, digamos `k`,
`U_1 < k` dá `U_1 ≤ k−1 < k = ⌊k⌋`; se não for inteiro, `U_1 < 1+2s/δ`
dá `U_1 ≤ ⌊1+2s/δ⌋`). Se `T = h` foi tomado de uma restrição `hi`
válida, `U_1 ≤ h = L_1` diretamente. Base feita.

**Passo indutivo.** Suponha `U_i ≤ L_i` para `i ≤ t`, com `1 ≤ t ≤ s−1`.
Quero `U_{t+1} ≤ L_{t+1}`. Defino o resto aproximado depois dos `t` primeiros
desconhecidos:

```
R*_t = R* / ∏_{i≤t} sup(U_i).
```

**Passo 1 — `R*_t > 1`.** Cada `sup(U_i) > 1`, e `t ≤ s−1`, logo
`∏_{i≤t} sup(U_i) ≤ ∏_{i<s} sup(U_i) < R*` (a primeira desigualdade porque
o produto até `t` é um subproduto do produto até `s−1`, com fatores `> 1`;
a segunda é a não-saturação). Portanto `R*_t > 1`. Aqui é essencial que
`t ≤ s−1`: para `t = s` o subproduto seria o produto todo e a desigualdade
`∏_{i≤s} sup(U_i) < R*` seria falsa em geral (o Lema 3.5(a) dá o sentido
oposto). É por isso que a recursão para em `L_s`, com `t = s−1`.

**Passo 2 — quanto maior que 1.** Como `sup(U) = U/(U−1)`:

```
R*_t = (n*/m*) · ∏_{i≤t} (U_i−1)/U_i
     = n*·∏_{i≤t}(U_i−1) / (m*·∏_{i≤t} U_i).
```

Isto é uma fração `> 1` (passo 1) com denominador inteiro
`D = m*·∏_{i≤t} U_i ≥ 1`. O Lema 2.6 dá `R*_t − 1 ≥ 1/D`. Note que o
Lema 2.6 não exige termos mínimos: qualquer denominador serve. Usar `m*`
em termos mínimos só aperta o teto; um `m` não-mínimo daria o mesmo lema
com tetos maiores. O que importa é que `m*` seja **um** denominador de `R*`
— e que seja o denominador do `R*` efetivamente usado, não de outro.

**Passo 3 — os desconhecidos restantes.** Pelo Lema 3.5(a) e
`I_C ≤ p_sup ≤ p*` (aqui entra `x_p ≥ I_p`, que dá `p* ≥ p_sup`):

```
∏_{i=1}^s sup(U_i) > 9/5/I_C ≥ 9/5/p* = R*.
```

Dividindo por `∏_{i≤t} sup(U_i) > 0`: `∏_{i=t+1}^s sup(U_i) > R*_t`.
Os `j = s−t` inteiros `U_{t+1} < … < U_s`, todos `≥ 2`, com produto de
`sup` acima de `ρ = R*_t`, satisfazem as hipóteses do Lema 3.5(b):
`ρ > 1` (passo 1) e `ρ ≤ R* ≤ R ≤ 45/31 < 2` (aqui entra o teto
`R ≤ 45/31` da §0 — sem ele o Lema 3.5(b) não se aplicaria). Logo

```
U_{t+1} < 1 + 2(s−t)/(R*_t − 1) ≤ 1 + 2(s−t)·D      (pelo passo 2)
        = 1 + 2(s−t)·m*·∏_{i≤t} U_i
        ≤ 1 + 2(s−t)·m*·∏_{i≤t} L_i                (hipótese indutiva)
        = L_{t+1}.
```

Portanto `U_{t+1} < L_{t+1}`, em particular `U_{t+1} ≤ L_{t+1}`. Isto
completa a indução, de `t = 1` até `t = s−1`, cobrindo `U_2, …, U_s`.
∎

### (c) Onde a prova poderia falhar — verificação passo a passo

Reviso cada hipótese usada, porque é aqui que mora o risco do passo de região:

1. **`x_p ≥ I_p` (logo `p* ≥ p_sup`, `R* ≤ R < 2`).** Usado no passo 3
   (para ter `9/5/I_C ≥ R*`) e no passo 3 (para ter `ρ = R*_t ≤ 2`, hipótese
   do Lema 3.5(b)). Se algum `x_p < I_p`, então `p*` poderia ser menor que
   `p_sup`, `R*` maior que `R`, e `R*_t` poderia exceder 2 — o Lema 3.5(b)
   deixaria de se aplicar e os tetos `L_i` seriam inválidos. **A escolha de
   `x_p` tem de ser exatamente a do §6.3** (ou qualquer outra com
   `x_p ≥ I_p`); trocar `sup(p)` por um valor menor que `I_p` quebra o lema.
2. **`m*` é o denominador do `R*` usado.** O passo 2 usa `D = m*·∏ U_i`
   como denominador de `R*_t`. Se a implementação calcular `R*` com uma
   escolha de `x_p` e `m*` com outra (por exemplo, `m*` do `R` exato em
   vez do `R*` aproximado, ou `m*` depois de arredondar `R*` para float),
   o `D` do passo 2 não é denominador de `R*_t` e a desigualdade
   `R*_t − 1 ≥ 1/D` é falsa. **É o ponto único mais perigoso do artigo**
   (plano §1): `R*`, `m*` e os `L_i` têm de ser computados juntos, com as
   mesmas escolhas de `x_p`, em aritmética exata. Um `m*` errado não
   produz erro visível — produz tetos `L_i` menores que o correto, e o
   passo de região mataria nós que contêm amigos.
3. **`T` precisa ser um teto de `U_1`.** A base usa `U_1 ≤ T`. Se `T` for
   tomado como `h` de uma restrição `hi` que não vale, ou como
   `⌊1+2s/δ⌋` com `δ` calculado a partir de um `p_sup` errado, a base cai
   e toda a recursão cai junto. (No nó residual, `T ≈ 6,1·10⁸`.)
4. **O fator 2 em `L_{t+1}`.** Ele vem do `2j` do Lema 3.5(b), que por sua
   vez vem de `ln ρ ≥ (ρ−1)/ρ ≥ (ρ−1)/2` usando `ρ ≤ 2`. Se alguém
   "otimizasse" o fator 2 para 1 (usando `ln ρ ≥ (ρ−1)/ρ` sem o `/2`),
   o teto ficaria menor que o correto — **erro de constante, não de
   sinal, mas com o mesmo efeito**: tetos inválidos. O 2 é necessário.
5. **A desigualdade estrita no passo 1.** `∏_{i≤t} sup(U_i) < R*` usa a
   não-saturação estrita (`< R*`) e `sup > 1`. Se a definição de saturado
   fosse `∏_{i<s} sup(U_i) ≥ R*` (como é) e um amigo tivesse
   `∏_{i<s} sup(U_i) = R*` exatamente, ele seria saturado, não entraria no
   lema — correto. O caso de igualdade não vaza para o lado não saturado.
6. **`s ≥ 2` basta para o lema; `s ≥ 3` é exigido pelo uso.** Para `s = 2`
   a prova acima funciona (`t = 1`, `j = 1`). Mas a Regra 6.5 precisa de
   `s−1 ≥ 2` (ver item 3). Não há problema, desde que o passo de região
   não seja aplicado com `s = 2`.
7. **Monotonicidade da indução.** O passo indutivo usa que o lado direito
   de (6.1) cresce com `U_1, …, U_t` — verdadeiro, pois
   `∏_{i≤t} U_i` cresce com cada `U_i`. Sem isso não se poderia substituir
   `U_i` por `L_i`. Verificado.
8. **Arredondamento de `L_i`.** Os `L_i` são inteiros por construção
   (`1 + 2(s−t)·m*·∏ L_i`). A conclusão `U_{t+1} < L_{t+1}` é estrita, logo
   `U_{t+1} ≤ L_{t+1} − 1`; o enunciado `≤ L_i` tem um inteiro de folga.
   Não há risco de arredondamento aqui — mas uma implementação que usasse
   `L_{t+1} = 2(s−t)·m*·∏ L_i` (sem o `+1`) estaria errada: a prova dá
   `U_{t+1} < 1 + 2(s−t)·D`, e sem o `+1` o teto seria
   `2(s−t)·D < 1 + 2(s−t)·D`, podendo excluir `U_{t+1} = 2(s−t)·D`.
   O `+1` é load-bearing.

### (d) Veredito

**PROVADO**, com as hipóteses explicitadas em (a) e os pontos de atenção
em (c). A prova acima é completa e não depende de nenhum passo não
justificado do artigo — ao contrário: ela é estritamente mais forte
(`U_i ≤ L_i − 1`). O risco real não está na matemática, e sim na
**correspondência entre a definição e a implementação**: `R*`, `m*`, `x_p`
e `T` têm de ser os mesmos em todos os lugares onde aparecem, em aritmética
exata. É o item que a Etapa 0.2 (checagem por força bruta) e a Etapa 0.4
(passo adversarial) precisam cobrir com mais cuidado, e é o motivo pelo
qual o plano marca este lema como o ponto único mais perigoso.

---

## 3. Regra 6.5 (passo de região) + herança da restrição [h, s−1, R*]

### (a) Enunciado como eu o entendi

**Definição 6.4 (restrição de saturação).** Para inteiros `h`, `k ≥ 2` e
racional `ρ₀ > 1`, a restrição `κ = [h, k, ρ₀]` significa:

```
U_1 ≤ h   e   ∏_{i=1}^k sup(U_i) ≥ ρ₀,
```

onde `U_1 < … < U_s` são os desconhecidos do nó. Usa-se só com `k = s−1`.

**Hipóteses da Regra 6.5.** Nó com `s ≥ 3`, `p_sup < 9/5`, `R* > 1`
(se `R* ≤ 1` o passo de região não é usado — todo amigo é saturado e a
dicotomia é vazia). Seja `r ∈ C` livre com `r ≤ 10⁶`, e seja `A` o teto da
Prop. 4.1 calculado com os tetos `L_1, …, L_s` do Lema 6.3. Seja

```
h = min(T, max{ U ≥ 2 : sup(U)^{s−1} > R* }).
```

**Tese.** Substituir o nó pelos filhos com `a_r` fixado em cada valor par
admissível em `[m(r), A]`, mais um filho cauda com `m(r)` elevado ao menor
valor admissível estritamente acima de `A` e com a restrição `[h, s−1, R*]`,
é uma regra correta. Em particular: **todo amigo na cauda (`a_r > A`) é
saturado** e satisfaz `U_1 ≤ h`.

**Herança (Def. 6.4).** Quando uma regra fixa um primo desconhecido (o
conjunto de desconhecidos muda), o filho **descarta** a segunda parte da
restrição (`∏ sup ≥ ρ₀`); a primeira parte (`U_1 ≤ h`) é mantida apenas se
nenhum primo fixado for `≤ h` (Lema 5.5(ii)). Regras que não fixam nada
(ramificação de expoente, aprofundamento, split (a)/(c)) passam a restrição
inalterada. Descartar restrição é sempre correto; manter uma restrição que
vale continua valendo.

### (b) Prova própria

**Preliminar — `h` está bem definido.** O conjunto
`{U ≥ 2 : sup(U)^{s−1} > R*}` é não vazio (`U = 2` dá `sup(2)^{s−1} =
2^{s−1} ≥ 4 > R*`, pois `R* < 2` e `s ≥ 3`) e limitado superiormente
(`sup(U) → 1` quando `U → ∞`, logo `sup(U)^{s−1} → 1 < R*`), portanto o
máximo existe e é um inteiro `≥ 2`. E `T ≥ 2` também. Logo `h` é um
inteiro bem definido.

**Passo 1 — os filhos particionam os valores de `a_r`.** Pelo Teorema W,
`a_r` é par e `≥ m(r)`. Os filhos exatos cobrem os valores pares em
`[m(r), A]`; a cauda cobre os valores pares `> A`. É uma partição: todo
amigo no nó tem `a_r` num dos dois casos. (Se `A < m(r)`, não há filhos
exatos e a cauda é o nó inteiro com a restrição — continua valendo o que
segue.)

**Passo 2 — quem está na cauda é saturado.** Seja `N` um amigo no nó com
`a_r > A`. Afirmo que `N` não pode ser não saturado: se fosse, o Lema 6.3
daria `U_i ≤ L_i` para todo `i`, e a Prop. 4.1 — aplicada a esse amigo, com
esses `L_i` — daria `a_r ≤ A`, contradição. (Aqui uso o parêntese da
Prop. 4.1: o teto vale **amigo por amigo**, não exigindo que todo amigo do
nó satisfaça `U_i ≤ L_i`; basta que este amigo satisfaça.) Logo `N` é
saturado: `∏_{i<s} sup(U_i) ≥ R*`.

**Passo 3 — `U_1 ≤ h` para um amigo saturado.** Como `s ≥ 3`, há pelo
menos dois fatores no produto `∏_{i<s} sup(U_i)`, e `U_1 < U_2` dá
`sup(U_1) > sup(U_2)`. Logo

```
sup(U_1)^{s−1} = sup(U_1)·sup(U_1)^{s−2} > sup(U_1)·∏_{i=2}^{s−1} sup(U_i)
               = ∏_{i<s} sup(U_i) ≥ R*.
```

(A desigualdade estrita do meio usa `s−2 ≥ 1`, isto é, `s ≥ 3`: há pelo
menos um fator `sup(U_1) > sup(U_i)` com `i ≥ 2`. Para `s = 2` ela seria
uma igualdade, e o passo falharia — ver (c).) Assim
`sup(U_1)^{s−1} > R*`, logo `U_1` pertence ao conjunto cujo máximo entra
em `h`, donde `U_1 ≤ max{U : sup(U)^{s−1} > R*}`. E `U_1 ≤ T` (base do
Lema 6.3). Portanto `U_1 ≤ min(T, max{…}) = h`.

**Passo 4 — conclusão.** O amigo da cauda satisfaz `U_1 ≤ h` e
`∏_{i<s} sup(U_i) ≥ R*`, isto é, a restrição `[h, s−1, R*]`, e tem
`a_r ≥` o novo `m(r)` (o menor par `> A`, que é `≤ a_r`). Logo pertence ao
filho cauda. Os amigos com `a_r ≤ A` pertencem aos filhos exatos. A regra
é correta. ∎

**Herança — prova de que descartar é sempre correto.** Um nó com restrição
`κ` descreve o conjunto de amigos que satisfazem `κ` (além das demais
condições). Se `κ'` é mais fraca que `κ` (isto é, `κ ⟹ κ'`), então todo
amigo que pertence ao nó com `κ` pertence também ao nó com `κ'`: o
conjunto só cresce. Descartar `κ` inteira, ou descartar uma de suas partes,
é enfraquecer. Logo, se uma regra é correta com a restrição mantida, ela
continua correta com a restrição descartada — a cobertura dos filhos só
pode aumentar. Isto vale para qualquer regra, qualquer restrição, sem
nenhuma hipótese adicional.

**Herança — prova de que manter o que vale continua valendo.** Se o filho
tem o **mesmo conjunto de desconhecidos** que o pai (nenhum primo fixado),
então `U_1, …, U_s` são os mesmos, e uma restrição que é uma afirmação
sobre eles continua verdadeira para os mesmos amigos. É o caso da
ramificação de expoente (R7), do aprofundamento e dos filhos (a) e (c) do
split. Para o filho (a) do split, que acrescenta `κ = B'`, a restrição
herdada é a conjunção `[min(h,B'), k, ρ₀]` — ambas as partes valem para o
amigo (`U_1 ≤ h` pela restrição herdada, `U_1 ≤ B'` pelo filho (a)) — e
para o filho (c) (`ℓ := B_min`) os desconhecidos não mudam. Também vale
para o filho cauda da própria Regra 6.5: o `m(r)` elevado não toca os
desconhecidos, e `R*` é um racional fixo do nó.

### (c) Onde a prova poderia falhar — e os contraexemplos de herança errada

**Hipóteses que o passo 3 exige de verdade.**

1. **`s ≥ 3`.** O passo 3 usa `sup(U_1)^{s−1} > ∏_{i<s} sup(U_i)`, que
   precisa de `s−1 ≥ 2` fatores com pelo menos um deles estrito. Para
   `s = 2` tem-se apenas `sup(U_1) ≥ R*` (a própria saturação), e o `h`
   definido com `>` estrito não seria válido. A Def. 6.4 exige `k ≥ 2`,
   isto é, `s ≥ 3` — consistente. Uma implementação que aplicasse a
   Regra 6.5 com `s = 2` estaria fora da hipótese.
2. **`R* > 1`.** Se `R* ≤ 1`, o conjunto `{U : sup(U)^{s−1} > R*}` é
   ilimitado (`sup(U)^{s−1} → 1 ≥ R*`… na verdade `> R*` para todo `U`
   se `R* < 1`, e para `R* = 1` também todo `U`), o máximo não existe e
   `h` não está definido. O artigo diz que o passo de região não é usado
   nesse caso; a implementação tem de respeitar isso.
3. **`A` tem de ser o teto da Prop. 4.1 com os `L_i` do Lema 6.3.**
   O passo 2 é um contrapositivo: `a_r > A ⟹` não-(não saturado). Ele
   depende de `A` ter sido calculado com os **mesmos** `L_i` do Lema 6.3.
   Se `A` for calculado com tetos menores (por exemplo, com um `T` errado
   ou um `m*` errado — ver item 2(c)), a Prop. 4.1 não se aplica ao amigo
   não saturado, o contrapositivo falha, e a cauda passa a conter amigos
   não saturados que não satisfazem a restrição. É a mesma vulnerabilidade
   do item 2, herdada aqui.
4. **Prop. 4.1 vale amigo por amigo.** O passo 2 usa que a Prop. 4.1 se
   aplica a um amigo específico que satisfaz `U_i ≤ L_i`, sem exigir que
   todos os amigos do nó satisfaçam. O artigo afirma isso explicitamente
   ("The bound holds friend by friend"). Se a Prop. 4.1 exigisse a
   hipótese para todo amigo do nó, o passo 2 seria inválido. Verifiquei
   no texto da Prop. 4.1: a prova usa `U_i ≤ L_i` só no passo 3
   (o termo `ω_r(L_i)`), amigo por amigo. OK.
5. **`r ≤ 10⁶`.** A Prop. 4.1 vale para todo `r`, mas o programa só a
   calcula para `r ≤ 10⁶` (custo de `m_t(r)`). A Regra 6.5 herda essa
   restrição: com `r > 10⁶` não há `A` disponível e o passo não se aplica.
   É limitação de implementação, não de matemática.

**Herança errada — três filhos que herdariam restrição que não vale.**

Construo os três casos em que herdar sem transformar perde um amigo.
Em todos, o amigo é concreto (números pequenos, verificáveis) e satisfaz
a restrição do pai.

(i) **Manter a segunda parte depois de fixar um primo.** Pai com `s = 4`,
desconhecidos `7, 11, 13, 17`, `R* = 1,3`. Restrição do pai:
`sup(7)·sup(11)·sup(13) = (7/6)(11/10)(13/12) = 1001/720 ≈ 1,390 ≥ 1,3` ✓
(saturado). Suponha que o fecho fixe `U_1 = 7`. O filho tem `s' = 3`,
desconhecidos `11, 13, 17`. Se o filho herdasse `[h, 2, 1,3]` inalterado,
ele afirmaria `sup(11)·sup(13) = (11/10)(13/12) = 143/120 ≈ 1,192 ≥ 1,3`,
que é **falso**. O amigo seria excluído do filho e perdido. É por isso que
a Def. 6.4 manda descartar a segunda parte quando um primo é fixado. O
descarte é necessário, não opcional.

(ii) **Manter a parte `hi` depois de fixar um primo `≤ h`.** Pai com
`s = 3`, desconhecidos `7, 13, 17`, `h = 11` (restrição `[11, 2, ρ₀]`
válida: `U_1 = 7 ≤ 11`). Suponha que o fecho fixe `U_1 = 7` (um primo
`≤ h`). O filho tem menor desconhecido `13 > 11`. Se o filho mantivesse
`κ = 11` ("menor desconhecido `≤ 11`"), o amigo seria excluído. É por
isso que o Lema 5.5(ii) manda descartar a parte `hi` quando algum primo
fixado é `≤ h`. Note que a condição do artigo ("nenhum primo fixado `≤ h`")
é suficiente mas não necessária: se o primo fixado `≤ h` não for `U_1`
(por exemplo, fixar `U_2 = 11` com `U_1 = 7` ainda desconhecido), manter
`U_1 ≤ h` continuaria válido — mas o artigo descarta por precaução, o que
é correto (descartar nunca quebra correção).

(iii) **Herdar a restrição inalterada depois de listar `U_1 = q`.**
Pai com `s = 3`, desconhecidos `7, 11, 13`, `ρ₀ = 1,25`, restrição
`[h, 2, 1,25]`: `sup(7)·sup(11) = 77/60 ≈ 1,283 ≥ 1,25` ✓. O filho
`U_1 = 7` tem desconhecidos `11, 13`. Herdar `[h, 2, 1,25]` inalterado
afirmaria `sup(11)·sup(13) ≈ 1,192 ≥ 1,25` — **falso**. A Regra 6.6 faz o
certo: divide por `sup(q)`, `ρ = 1,25/(7/6) = 15/14 ≈ 1,0714`, e o filho
carrega `sup(U_2) ≥ 15/14`, isto é, `U_2 ≤ 15` — verdadeiro (`U_2 = 11`).
Este caso mostra por que a frase do artigo "pass the constraint on
unchanged to every child" **não pode** ser lida literalmente para os filhos
listados: a segunda metade da mesma frase ("the split and narrowing list
their children by Rule 6.6 below") é que resolve — os filhos listados
recebem a restrição **transformada** pela Regra 6.6, não a inalterada. Ver
o achado de redação em (d).

### (d) Veredito

**PROVADO**, com as hipóteses `s ≥ 3`, `R* > 1`, `r ≤ 10⁶` livre, e `A`
calculado com os `L_i` do Lema 6.3. A herança está correta como definida:
descartar é sempre correto (provado acima sem hipóteses), manter o que
vale continua valendo quando os desconhecidos não mudam, e os três modos
de herdar errado são exibidos em (c) com contraexemplos concretos.

**Achado (redação, não matemática):** a frase da Def. 6.4, "Rules that pin
nothing (…) pass the constraint on unchanged to every child", é ambígua —
lida literalmente, ela mandaria herdar `[h, k, ρ₀]` inalterada nos filhos
listados `U_1 = q`, o que o contraexemplo (iii) mostra ser incorreto. O
artigo se corrige na segunda metade da frase (os filhos listados seguem a
Regra 6.6), mas um implementador que lesse só a primeira metade
introduziria exatamente o erro que o item (iii) exibe. Recomendo que a
nossa implementação trate isso como regra explícita: **fixou `U_1 = q`,
transforme por 6.6; nunca herde inalterada**. É um ponto para o passo
adversarial da Etapa 0.4 e para um teste de mutação (herança inalterada
tem de ser morta pelos plantados da banda).

---

## 4. Lema 6.7 (teste inteiro, s = 3) + Regra 6.6(ii) (listagem saturada)

### (a) Enunciado como eu o entendi

**Hipóteses.** Nó com `s = 3` desconhecidos carregando a restrição
`[h, k, ρ₀]` com `k = s−1 = 2` (ou seja, `U_1 ≤ h` e
`sup(U_1)·sup(U_2) ≥ ρ₀`, `ρ₀ > 1`). Lista-se o menor desconhecido
`U_1 = q`, primo, `q ∈ (ℓ, h]`, `q ∉ C`. Põe-se `ρ = ρ₀/sup(q)`.
Se `ρ ≤ 1`, o filho não recebe restrição. Se `ρ > 1`, define-se

```
H(q) = ⌊ ρ/(ρ−1) ⌋.
```

Escrevem-se `ρ₀ = n/m` (quaisquer inteiros positivos; não precisa ser em
termos mínimos) e `p_min/(9/5) = a/b` (inteiros positivos). Põe-se
`d = n(q−1) − m·q`.

**Teses.**

- (Lema 6.7) `ρ > 1 ⟺ d > 0`; nesse caso `H(q) = ⌊n(q−1)/d⌋`. E a
  condição de morte (6.3), `p_min·I(q²)·I(H(q)²) ≥ 9/5`, vale se e somente
  se `a·(q²+q+1)·(H²+H+1) ≥ b·q²·H²` (com `H = H(q)`).
- (Regra 6.6(ii)) Se `H(q) ≤ q`, ou se (6.3) vale, o filho `U_1 = q` é
  vazio. Senão, o filho carrega a restrição `hi` `κ = H(q)` (isto é,
  `U_2 ≤ H(q)`, onde `U_2` é o menor desconhecido do filho).

### (b) Prova própria

**Passo 1 — de onde vem `ρ` e `H(q)`.** A restrição do pai diz
`sup(U_1)·sup(U_2) ≥ ρ₀`. No filho `U_1 = q`, dividindo por
`sup(q) > 0`: `sup(U_2) ≥ ρ₀/sup(q) =: ρ`. É a equação (6.2) do artigo
para `k = 2`. Agora resolvo `sup(U_2) ≥ ρ` para `U_2`:

```
U_2/(U_2−1) ≥ ρ  ⟺  U_2 ≥ ρ(U_2−1)  ⟺  ρ ≥ U_2(ρ−1)  ⟺  U_2 ≤ ρ/(ρ−1),
```

onde a última equivalência usa `ρ − 1 > 0` (isto é, `ρ > 1` — se `ρ ≤ 1`
não há nada a resolver e o filho não recebe restrição). Como `U_2` é
inteiro, `U_2 ≤ ⌊ρ/(ρ−1)⌋ =: H(q)`. O piso é o **teto inteiro exato**:
qualquer inteiro `≤ ρ/(ρ−1)` é `≤ ⌊ρ/(ρ−1)⌋`, e `H(q)` é atingível como
teto. Se `H(q) ≤ q`, então `U_2 ≤ H(q) ≤ q = U_1 < U_2`, contradição —
o filho é vazio. Este é o primeiro critério de morte.

**Passo 2 — a desigualdade que mata (6.3).** Para um amigo no filho,
a equação (3.2) com três desconhecidos dá

```
9/5 = I_C · I(q^{a_1}) · I(U_2^{a_2}) · I(U_3^{a_3}).
```

Limito cada fator por baixo, usando só fatos monótonos:

- `I_C ≥ p_min` (definição de `p_min`, produto dos pisos);
- `I(q^{a_1}) ≥ I(q²)`, pois `a_1 ≥ 2` e `I(q^a)` cresce com `a`;
- `I(U_2^{a_2}) ≥ I(U_2²) ≥ I(H(q)²)`, pois `a_2 ≥ 2`, `U_2 ≤ H(q)` (passo 1)
  e `I(x²)` **decresce** com `x`;
- `I(U_3^{a_3}) > 1` (todo `I(n) > 1` para `n > 1`).

Multiplicando, e usando que o último fator é **estritamente** maior que 1
enquanto os demais são `≥` os pisos:

```
9/5 = I_C·I(q^{a_1})·I(U_2^{a_2})·I(U_3^{a_3})  >  p_min·I(q²)·I(H(q)²)·1.
```

A desigualdade é estrita. Logo, se `p_min·I(q²)·I(H(q)²) ≥ 9/5`, então
`9/5 > p_min·I(q²)·I(H(q)²) ≥ 9/5`, contradição: nenhum amigo pertence ao
filho. É a condição (6.3), segundo critério de morte. Note que a
estritura vem **só** de `I(U_3^{a_3}) > 1`: os outros três fatores podem
atingir seus pisos simultaneamente (isso aconteceria se `I_C = p_min`,
`a_1 = a_2 = 2` e `U_2 = H(q)`), e mesmo assim a desigualdade final é
estrita. É isto que legitima o `≥` no teste — ver a análise de sinal em (c).

O filho sobrevivente carrega `κ = H(q)`: pelo passo 1, seu menor
desconhecido `U_2` satisfaz `U_2 ≤ H(q)`, que é exatamente uma restrição
`hi` no sentido do Lema 5.5, utilizável depois para matar o filho
(`p_min·I(H(q)²) > 9/5`, etc.).

**Passo 3 — a forma inteira (Lema 6.7).** Primeiro `ρ` e `H(q)` em
inteiros. Como `sup(q) = q/(q−1)`:

```
ρ = ρ₀/sup(q) = (n/m)·(q−1)/q = n(q−1)/(m·q).
```

Como `m·q > 0`: `ρ > 1 ⟺ n(q−1) > m·q ⟺ d := n(q−1) − m·q > 0`. E,
quando `d > 0`:

```
ρ − 1 = [n(q−1) − m·q]/(m·q) = d/(m·q),
ρ/(ρ−1) = [n(q−1)/(m·q)] / [d/(m·q)] = n(q−1)/d.
```

Logo `H(q) = ⌊n(q−1)/d⌋`. (Se `d = 0`, então `ρ = 1` e `ρ/(ρ−1)` não
existe — coerente com "se `ρ ≤ 1`, sem restrição". Se `d < 0`, `ρ < 1`,
idem.) Não é preciso que `n/m` esteja em termos mínimos: trocar
`(n, m)` por `(kn, km)` multiplica numerador e denominador de
`n(q−1)/d` pelo mesmo `k`, sem mudar o valor.

Agora o teste. Para qualquer inteiro `x ≥ 1`,
`I(x²) = 1 + 1/x + 1/x² = (x²+x+1)/x²`. Logo (6.3) é

```
p_min · (q²+q+1)/q² · (H²+H+1)/H² ≥ 9/5.
```

Escrevo `p_min = (9/5)·(a/b)`, isto é, `p_min/(9/5) = a/b`. Substituindo
e dividindo ambos os lados por `9/5 > 0`:

```
(a/b)·(q²+q+1)(H²+H+1)/(q²H²) ≥ 1.
```

Multiplico por `b·q²·H² > 0` (todos os fatores positivos — aqui entra
`H(q) ≥ 1`, que vale porque `ρ/(ρ−1) > 1` sempre que `ρ > 1`):

```
a·(q²+q+1)·(H²+H+1) ≥ b·q²·H².     ∎
```

Cada manipulação é uma multiplicação/divisão por número positivo ou uma
substituição de definição; nenhuma desigualdade muda de sentido no caminho.
A equivalência é exata, não aproximada.

### (c) Onde a prova poderia falhar — arredondamento de H(q) e o sinal ≥ vs >

**O arredondamento de `H(q)`: três casos, só um é perigoso.**

O papel de `H(q)` é duplo: (i) é o teto de `U_2` usado como piso de
`I(U_2^{a_2}) ≥ I(H²)` no passo 2; (ii) é a restrição `hi` do filho
sobrevivente. Em ambos os papéis, o que importa é que `H` seja **um teto
válido de `U_2`** (isto é, `U_2 ≤ H` para todo amigo no filho). Analiso:

| Variante | `U_2 ≤ H`? | Teste (6.3) | Veredito |
|---|---|---|---|
| `H = ⌊ρ/(ρ−1)⌋` (o artigo) | Sim, e é o menor teto inteiro | O mais forte possível | **Correto e ótimo** |
| `H = ⌈ρ/(ρ−1)⌉` (para cima) | Sim (`U_2 ≤ ρ/(ρ−1) ≤ ⌈·⌉`) | Mais fraco: `H` maior ⟹ `I(H²)` menor ⟹ produto menor ⟹ mata menos | **Correto, mas mais fraco** (perde mortes, não mata vivos) |
| `H = ⌊ρ/(ρ−1)⌋ − 1` (um a menos) | **Não**: se `U_2 = ⌊ρ/(ρ−1)⌋`, então `U_2 > H` | Pode matar um filho vivo: `I(U_2²) < I(H²)`, o piso usado no passo 2 é falso | **INCORRETO** — é a classe de erro `<` vs `≤` |

Ou seja: arredondar para cima é seguro (só custa eficácia); arredondar
para baixo além do piso é incorreto. O piso é o valor exato — não há folga
para baixo. Note a assimetria: o erro perigoso é **subestimar** o teto, não
superestimá-lo. Uma implementação que computasse `H(q)` com float e
arredondasse para baixo um valor como `203,0000000001` para `203` estaria
certa; mas se o float dissesse `202,9999999999` quando o valor exato é
`203`, o piso daria `202` — **um a menos, incorreto**. É por isso que o
Lema 6.7 existe: `H(q) = ⌊n(q−1)/d⌋` é computável em inteiros exatos, sem
float. Qualquer implementação em float aqui é um risco, não uma otimização.

Um detalhe: se `ρ/(ρ−1)` for inteiro, piso e teto coincidem e as três
variantes colapsam — não há o que discutir. E `H(q) ≥ 1` sempre (pois
`ρ/(ρ−1) > 1`), logo `I(H²)` nunca divide por zero.

**O sinal `≥` vs `>` no teste (6.3).** A prova do passo 2 dá a
desigualdade **estrita** `9/5 > p_min·I(q²)·I(H²)` para todo amigo no
filho. Portanto:

- Com `≥` (o artigo): se `p_min·I(q²)·I(H²) ≥ 9/5`, contradição com a
  desigualdade estrita — o filho é vazio. **Correto.** E é o teste mais
  forte: ele mata também o caso de igualdade
  `p_min·I(q²)·I(H²) = 9/5` (que pode ocorrer como identidade racional
  entre os três números, sem nenhum amigo envolvido — a desigualdade
  estrita mostra que nenhum amigo pode estar lá mesmo assim).
- Com `>` (estrito): também correto (se o produto é `> 9/5`, contradição
  do mesmo jeito), mas **mais fraco**: deixa vivo o caso de igualdade.
  A perda é mínima (a igualdade exata é raríssima), mas é perda.

Nenhum dos dois é incorreto. O erro perigoso seria o sentido oposto:
usar `≤` no teste, ou derivar `H(q)` com a desigualdade invertida
(`sup(U_2) ≥ ρ ⟹ U_2 ≥ ρ/(ρ−1)`), o que faria de `H` um **piso** de `U_2`
e invalidaria `I(U_2²) ≥ I(H²)` (pois `U_2 ≥ H` dá `I(U_2²) ≤ I(H²)`).
A direção da resolução de `sup(U_2) ≥ ρ` foi verificada no passo 1:
`U_2/(U_2−1) ≥ ρ ⟺ ρ ≥ U_2(ρ−1)`, e como `ρ−1 > 0`, `U_2 ≤ ρ/(ρ−1)`.
Correta.

**Outros pontos.**

- **O descarte prévio `p_min·I(q²) ≥ 9/5` (§6.5).** Antes da Regra 6.6,
  um `q` com `p_min·I(q²) ≥ 9/5` é pulado: `9/5 = I_C·I(q^{a_1})·∏_{i≥2}
  I(U_i^{a_i}) > p_min·I(q²)`, pois `I_C ≥ p_min`, `I(q^{a_1}) ≥ I(q²)` e
  `∏_{i≥2} I(U_i^{a_i}) > 1` (aqui `s ≥ 2` basta). A desigualdade é estrita
  pelo mesmo motivo (o produto dos demais fatores é `> 1`), logo o `≥` no
  descarte é correto, pelo mesmo argumento. Se `s = 1`, o produto vazio
  vale 1 e a desigualdade deixaria de ser estrita — mas a Regra 6.6 é
  usada com `s ≥ 3`. OK.
- **`H(q) ≤ q ⟹ vazio`.** Usa `U_2 > U_1 = q` (primos distintos, em
  ordem crescente) e `U_2 ≤ H(q)`. Se `H(q) ≤ q`, contradição. Com `H`
  arredondado para cima continuaria correto; com `H` um a menos, seria
  incorreto (mataria um filho com `U_2 = ⌊ρ/(ρ−1)⌋ > q`). Mesmo padrão.
- **Aritmética exata.** O teste inteiro envolve produtos como
  `a·(q²+q+1)·(H²+H+1)` com `q, H ∼ 10⁸`, isto é, números de `∼ 10³²`–`10³³`
  (vezes `a, b`). Em inteiros de precisão arbitrária (Python, PARI) não há
  problema; em largura fixa haveria overflow silencioso. É caveat de
  implementação, não da matemática.
- **A Regra 6.6(i) (`k ≥ 3`).** Não é o foco deste item, mas verifiquei a
  peça análoga: `sup(U_2)^{k−1} > ∏_{i=2}^k sup(U_i) ≥ ρ` usa
  `sup(U_2) > sup(U_i)` para `i ≥ 3` e `k−1 ≥ 2` fatores — correto, e o
  `H = max{U : sup(U)^{k−1} > ρ}` é o análogo do `H(q)` com a mesma
  análise de arredondamento (o `max` com `>` estrito é o teto exato;
  trocar `>` por `≥` daria um `H` um maior — seguro, mais fraco).

### (d) Veredito

**PROVADO** — Lema 6.7 e Regra 6.6(ii), com as manipulações exibidas passo
a passo e equivalências exatas. **Análise de erro:**

- `H(q) = ⌊ρ/(ρ−1)⌋` é o teto inteiro exato; arredondar para cima é
  correto-mas-fraco; arredondar um a menos é **incorreto** (mata filhos
  vivos) — é a classe de erro `<` vs `≤` que o projeto já pegou duas vezes.
- O sinal `≥` no teste é correto e ótimo (a desigualdade verdadeira é
  estrita, graças a `I(U_3^{a_3}) > 1`); `>` seria correto-mas-fraco.
- **Exigência de implementação:** `H(q)` e o teste têm de ser computados
  em inteiros exatos (`⌊n(q−1)/d⌋` e `a(q²+q+1)(H²+H+1) ≥ b·q²·H²`); float
  aqui é risco de um erro de arredondamento para baixo, silencioso e em
  massa (5,16·10⁹ candidatos no `k = 10` do artigo).

---

## 5. Lema 6.10, Regra 6.11 (cofatores coprimos), Lema 6.12 (família justa) e Prop. 7.1

### (a) Enunciado como eu o entendi

**Definição 6.9 (cofator não fatorado).** Ao fatorar uma peça `Φ_d(p)` de
`σ(p^{F(p)})` no fecho (R3), removem-se os fatores primos `< 10⁵`, os
primos de `C ∪ {3}` e os primos já fixados. Se o resto `c > 1` é composto,
não é potência de primo, e é grande demais para fatorar dentro do orçamento,
`c` é um cofator não fatorado.

**Hipóteses comuns.** `c_1, …, c_t` são os cofatores não fatorados
produzidos num nó; `P` é o produto de **todos** os primos fixados nesse nó;
`F ⊆ {c_1, …, c_t}` é uma família dois a dois coprima, com cada `c ∈ F`
coprimo a `P`.

**Teses.**

- (Lema 6.10) Um cofator não fatorado `c` tem pelo menos dois fatores
  primos distintos, e cada um deles é um primo desconhecido de `S`
  (elemento de `S \ C`).
- (Regra 6.11) Se `#pins + 2·#F > s`, o nó é vazio.
- (Lema 6.12) Se nenhum primo foi fixado e `2·#F = s`, então todo primo
  desconhecido divide `∏_{c∈F} c`, e cada `c ∈ F` tem exatamente dois
  fatores primos distintos.
- (Prop. 7.1) A regra de fecho antiga do `f4ac551` — descartar quando
  `#pins + e > s`, com `e` igual ao dobro do maior número de cofatores não
  fatorados vindos de um único primo conhecido — é **incorreta**. O
  contraexemplo: `p₃ = 1091`, `σ(1091²) = 1191373` primo;
  `q₁ = 50038757`, `σ(50038757²) = 1191373 × 2101673659`, com `2101673659`
  primo. Com orçamento de fatoração abaixo de 52 bits e a ordem `q₁, p₃`,
  o nó `C = {5, p₃, q₁}`, `F = 2`, `s = 2` é descartado pela regra antiga,
  embora precise de exatamente dois desconhecidos.

### (b) Prova própria

**Lema 6.10.** `c` é composto e não é potência de primo, logo tem pelo
menos dois fatores primos distintos (um composto que é potência de primo
tem um só fator primo distinto; negando, há ≥ 2). Seja `q` um fator primo
de `c`. Então `q | Φ_d(p) | σ(p^{F(p)}) | σ(N)`, logo `q ∈ S ∪ {3}` pelo
Lema 2.2 (todo fator primo de `σ(N) = 9N/5` é 3 ou primo de `N`). Mas `q`
não é 3 nem está em `C` nem é um primo já fixado — todos foram removidos
de `c` na Def. 6.9. Logo `q ∈ S \ C`: um primo desconhecido. ∎

Duas observações de tempo, importantes para o uso: (i) a conclusão "é um
primo desconhecido" vale **no instante em que `c` é produzido**; um primo
fixado **depois** pode dividir `c` (é exatamente o defeito da Prop. 7.1) —
nesse instante posterior, esse fator já não é desconhecido. A Regra 6.11
resolve isso exigindo `gcd(c, P) = 1` com `P` o produto de **todos** os
pins do nó, o que restaura a conclusão no instante do uso. (ii) A remoção
dos primos `< 10⁵` não é usada no lema — qualquer fator primo de `c`,
removido ou não, dividiria `σ(N)` e cairia em `S ∪ {3}`.

**Regra 6.11.** Seja `N` um amigo no nó. Os pins são primos distintos de
`S \ C` (cada pin foi movido de `S \ C` para `C`, e são distintos por
serem um conjunto). Para cada `c ∈ F`, o Lema 6.10 dá ≥ 2 fatores primos
distintos, todos em `S \ C`; nenhum deles é um pin, pois `gcd(c, P) = 1`;
e dois membros distintos de `F` não compartilham fator primo, pois são
coprimos entre si. Portanto os primos desconhecidos de `N` incluem os
`#pins` pins e, para cada `c ∈ F`, pelo menos 2 primos distintos, todos
diferentes entre si. Total: pelo menos `#pins + 2·#F` primos desconhecidos
distintos. Mas `N` tem exatamente `s`. Se `#pins + 2·#F > s`, contradição:
o nó é vazio. ∎

**Lema 6.12.** Suponha `#pins = 0` e `2·#F = s`. Pela contagem da prova
da Regra 6.11, os membros de `F` contêm pelo menos `2·#F = s` primos
desconhecidos distintos. Há exatamente `s` desconhecidos, logo **são**
todos eles: todo desconhecido divide algum `c ∈ F`, isto é, divide
`∏_{c∈F} c`. E nenhum `c ∈ F` pode ter um terceiro fator primo distinto:
se tivesse, o total seria `≥ 2·(#F−1) + 3 = 2·#F + 1 = s+1 > s`,
contradição. Como cada `c` tem pelo menos dois (Lema 6.10), cada um tem
**exatamente** dois fatores primos distintos. ∎

**Prop. 7.1 — verificação dos números (conta minha, aritmética exata).**

```
σ(1091²) = 1 + 1091 + 1091² = 1 + 1091 + 1190281 = 1191373,  primo  (21 bits).
σ(50038757²) = 1 + 50038757 + 50038757² = 2503877252143807  (52 bits)
             = 1191373 × 2101673659,  com 2101673659 primo (31 bits).
```

(Conferido com `sympy`: `factorint(2503877252143807) = {1191373: 1,
2101673659: 1}`; `isprime` verdadeiro para os três.) A ordem de
processamento `q₁` antes de `p₃`, com orçamento abaixo de 52 bits:

- `σ(q₁²)` tem 52 bits, não é fatorado dentro do orçamento: vira um
  cofator não fatorado, `e = 2·1 = 2`.
- `σ(p₃²) = 1191373` é primo e é fixado: `#pins = 1`.
- Regra antiga: `#pins + e = 1 + 2 = 3 > 2 = s` — nó descartado.

Mas `1191373` divide o cofator `σ(q₁²) = 1191373 × 2101673659`: o cofator
só exige **um** primo desconhecido a mais (`2101673659`), e o nó precisa
de exatamente dois desconhecidos (`1191373` fixado + `2101673659`) — cabe
em `s = 2`. O descarte é incorreto. ∎

**A regra corrigida (6.11) não comete o erro.** No mesmo nó,
`F = {c}` com `c = σ(q₁²)` e `P = 1191373`: `gcd(c, P) = 1191373 ≠ 1`,
logo `c` **não** pode entrar em `F`. Então `#F = 0` e
`#pins + 2·#F = 1 ≤ 2`: nenhum descarte. Correto.

**A premissa de coprimalidade do §7.** O artigo justifica que os cofatores
de **um mesmo** primo `p` são dois a dois coprimos: eles vêm de peças
distintas `Φ_d(p)`, `Φ_{d'}(p)`; pelo Lema 2.3, um primo que divide ambas
divide `dd'`; sendo primo, divide `d` ou `d'`, logo é `≤ max(d, d') < 10⁵`
(o artigo impõe `d < 10⁵`); e os primos `< 10⁵` foram removidos de cada
cofator (Def. 6.9). Logo `gcd = 1`. Verifiquei o teto `d < 10⁵`: sob a
configuração do §8 (`φ(d) ≤ 2000`), o maior `d` com `φ(d) ≤ 2000` é
`9240 < 10⁵` — a premissa vale com folga. Mas note: isto só cobre
cofatores do **mesmo** `p`. Para cofatores de primos distintos, a
coprimalidade **não** é automática e tem de ser verificada por `gcd`
— a Regra 6.11 a exige como hipótese (`F` dois a dois coprima), não como
fato.

### (c) Onde a prova poderia falhar

- **A hipótese `gcd(c, P) = 1` é o coração da correção.** Sem ela, a
  contagem da Regra 6.11 volta a ser a regra antiga, com o mesmo defeito
  da Prop. 7.1. Uma implementação que computasse `P` só com os pins
  "até aqui" (em vez de todos os pins do nó) reintroduziria o erro: um
  pin posterior dividindo um cofator anterior não seria visto. A ordem de
  processamento dos expoentes fixos não pode influenciar o resultado —
  é exatamente o que o contraexemplo exibe.
- **A hipótese "dois a dois coprimos" de `F` tem de ser verificada, não
  assumida.** O §7 só a prova para cofatores de um mesmo primo. Se a
  implementação aplicar a Regra 6.11 a cofatores de primos distintos sem
  checar os `gcd`s, dois cofatores poderiam compartilhar um fator primo e
  a contagem `#pins + 2·#F` contaria esse primo duas vezes — descarte
  incorreto. (O artigo aplica a regra corrigida "aos cofatores de cada
  primo isoladamente", onde a premissa vale; estender a vários primos
  exige a checagem.)
- **Lema 6.10 é sensível ao instante.** Como notado em (b), "cada fator
  primo de `c` é um desconhecido" vale no instante da produção. A Regra
  6.11 usa o lema no instante da aplicação, e é o `gcd(c, P) = 1` que faz
  a ponte. Se alguém citasse o Lema 6.10 fora desse contexto (por exemplo,
  para afirmar que um cofator antigo ainda só tem fatores desconhecidos),
  estaria errado.
- **Def. 6.9 exclui potências de primo.** Se `c = q^k`, não é um cofator
  não fatorado (e o Lema 6.10 não se aplica a ele). Uma potência de primo
  é resolúvel por outro caminho (a raiz `q` é determinada). Não é lacuna
  do lema — é delimitação da definição — mas uma implementação que
  tratasse `q^k` como cofator contaria `k` primos em vez de 1.
- **O teto `d < 10⁵`.** A prova de coprimalidade do §7 depende dele. Sob
  `φ(d) ≤ 2000` ele vale com folga (`d ≤ 9240`), mas se uma implementação
  avaliasse peças com `d ≥ 10⁵` sem remover os primos compartilhados, a
  premissa cairia. É hipótese de configuração, não teorema.
- **Lema 6.12, caso `#F = 0`.** Se `#F = 0`, então `2·#F = 0 = s`
  exigiria `s = 0`, fora do escopo da §6 (`s ≥ 2`). Não há caso de borda
  aqui.

### (d) Veredito

**PROVADO** — Lema 6.10, Regra 6.11 e Lema 6.12, com provas completas; e
**Prop. 7.1 CONFIRMADA** pelos números verificados exatamente
(`σ(1091²) = 1191373` primo; `σ(50038757²) = 1191373 × 2101673659`, ambos
os fatores primos, 52 bits; contagem antiga `1 + 2 = 3 > 2`, descarte
incorreto; regra corrigida não descarta). A correção do artigo (exigir
`gcd(c, P) = 1` com `P` de **todos** os pins) é exatamente o remendo que o
contraexemplo exige — e coincide com o refinamento de base coprima que o
projeto já tinha (regressão existente em `tests/test_omega_k.py`).

---

## 6. Resumo dos vereditos e implicações para a Etapa 0

| Item | Veredito |
|---|---|
| 1. Aprofundamento (§6.2), `τ = 1/(n_f·T³)`, expoente 3 | **PROVADO** (ressalva de borda: `n_f = 0` precisa de tratamento explícito) |
| 2. Lema 6.3 (tetos do caso não saturado) | **PROVADO** (mais forte que o enunciado: `U_i ≤ L_i − 1`) |
| 3. Regra 6.5 (passo de região) + herança de `[h, s−1, R*]` | **PROVADO** (achado de redação: a frase "pass unchanged" é ambígua; ver §3(d)) |
| 4. Lema 6.7 (teste inteiro) + Regra 6.6(ii) | **PROVADO** (análise de arredondamento e de sinal completa) |
| 5. Lema 6.10, Regra 6.11, Lema 6.12, Prop. 7.1 | **PROVADO**; Prop. 7.1 **confirmada** numericamente |

**Nenhum item FALSO; nenhuma LACUNA matemática.** Os cinco blocos da
maquinaria da banda estão re-derivados com prova própria e passam no
escrutínio. O que a Etapa 0 ainda precisa cobrir antes de qualquer
implementação (não são lacunas nas provas — são exigências de
implementação que as provas revelaram):

1. **Correspondência definição↔implementação no Lema 6.3 / Regra 6.5**
   (o ponto único mais perigoso): `R*`, `m*`, `x_p` e `T` têm de ser os
   mesmos em todos os lugares, em aritmética exata. É o que a Etapa 0.2
   (força bruta com `Fraction`) e a Etapa 0.4 (adversarial) devem atacar
   primeiro — um `m*` ou `T` errado produz tetos menores que o correto e
   mortes incorretas em massa, sem sintoma visível.
2. **Aritmética exata no teste inteiro (Lema 6.7):** `H(q) = ⌊n(q−1)/d⌋`
   e `a(q²+q+1)(H²+H+1) ≥ b·q²·H²` em inteiros; float é proibido aqui
   (um arredondamento para baixo de `H(q)` mata filhos vivos). Teste de
   mutação correspondente: trocar piso por piso−1 tem de ser morto pelos
   plantados.
3. **Herança de restrição como regra explícita:** fixou `U_1 = q`,
   transforme por 6.6; nunca herde `[h, k, ρ₀]` inalterada. Teste de
   mutação: herança inalterada tem de ser morta pelos plantados da banda
   (o contraexemplo do §3(c)(iii) é um plantado pronto).
4. **Regra 6.11:** `P` tem de incluir **todos** os pins do nó (não só os
   "até aqui"), e a coprimalidade de `F` tem de ser verificada por `gcd`
   quando os cofatores vêm de primos distintos (o §7 só a prova para um
   mesmo primo, com `d < 10⁵` — verificado: `d ≤ 9240` sob `φ(d) ≤ 2000`).
5. **Caso de borda `n_f = 0`** no aprofundamento (pular quando não há
   primo livre) e **`R* ≤ 1`** no passo de região (não aplicar).

Com isto, a Etapa 0.1 (provas próprias da maquinaria da banda) está
cumprida para os cinco itens. Falta, para o critério de saída da Etapa 0:
a checagem por força bruta de cada lema (0.2), os testes diferenciais
(0.3) e o passo adversarial formal sobre estas provas e sobre o desenho
(0.4) — nenhum dos quais é objeto deste documento.
