# Plano de reprodução independente — Fifka, ω(N) ≥ 11 (arXiv:2611.28126)

Data: 2026-12-01. Estado: leitura do preprint completa (19 páginas, texto integral),
nota do repo lida (`literature/note_2611.28126.md`), ponto de parada do projeto
confirmado no código e em `results/PHASE_1.md` §8.8. Nada foi rodado, nada do código
do Fifka foi baixado. Este plano é leitura + desenho; executar qualquer etapa
precisa do aval do Dan.

Fontes: Fifka v1 (18/11/2026, math.GM, não revisado); `caioross/solitary10`
commit 4ee5268 (clone em `~/workspace/solitary10`); nota do estado atual em
`~/workspace/your_files/estado-atual-solitary10.md`.

## 1. A dicotomia de saturação, em linguagem simples

### O problema que ela resolve

Num nó quase-justo, o índice que falta para chegar a 9/5 é minúsculo
(δ ≈ 10⁻⁸ no nó residual). O índice sozinho só diz que o menor primo
desconhecido U₁ está abaixo de um teto T enorme — e nada sobre U₂ e U₃.
Enumerar U₁ custaria ~26 milhões de primos, cada um com sua subárvore.
É aí que o método do projeto para: ele só fecha nós quase-justos com no
máximo dois desconhecidos.

### O que a dicotomia diz

Olhe para os s−1 menores desconhecidos **no máximo que eles podem
contribuir** (cada um no seu sup, p/(p−1)). Dois casos, e só dois:

- **Saturado:** esses s−1 menores, no máximo, já alcançam o que falta
  (∏ sup(Uᵢ) ≥ R*). Então o maior desconhecido pode ser arbitrariamente
  grande — ele não precisa ser limitado, porque os menores já fazem o
  trabalho. Mas isso aperta os menores uns contra os outros: depois de
  listar U₁ = q, o próximo U₂ fica espremido numa janela finíssima
  (largura de terceira ordem), e quase todo q morre num teste inteiro
  barato (Lema 6.7). No k = 10 do Fifka, 5,16×10⁹ candidatos q foram
  descartados assim.
- **Não saturado:** os s−1 menores, nem no máximo, alcançam o que falta.
  Então o maior desconhecido **não pode** ser grande — e o Lema 6.3 dá um
  teto finito e explícito para **todos** os desconhecidos
  (L₁ = T, L_{t+1} = 1 + 2(s−t)·m*·∏Lᵢ, com m* o denominador de R*).
  Com todos limitados, o teto de expoente de Thackeray (Prop. 4.1) vale,
  e o passo de região (Regra 6.5) ramifica o expoente de um primo livre
  até o teto A — quem passar de A cai no caso saturado, por exclusão.

Em uma frase: **ou os menores já bastam (e aí eles se espremem até
morrer um a um), ou ninguém pode ser grande (e aí o teto de expoente
fecha o nó).** Não há terceiro caso — essa é a dicotomia.

### Por que ela funciona (o truque técnico)

Três peças a sustentam:

1. **Aprofundamento (§6.2):** antes de tudo, ramificam-se os expoentes
   livres até que pmin e psup concordem a menos de ~T⁻³. Isso faz δ e δ*
   (o déficit real e o déficit aproximado) concordarem na terceira casa —
   sem isso a janela que espreme U₂ seria larga demais para matar alguém.
2. **Frações simples (§6.3):** cada I_p é trocado por x_p ≥ I_p, usando
   sup(p) = p/(p−1) quando está perto o bastante. Isso mantém pequeno o
   denominador m* de R* = (9/5)/∏x_p — e m* pequeno é o que mantém os
   tetos Lᵢ do Lema 6.3 usáveis. Sem essa troca, os denominadores
   exatos de I(p^a) com a grande explodiriam os tetos.
3. **O teste inteiro (Lema 6.7):** a condição de morte do caso saturado
   vira uma desigualdade só com inteiros —
   a(q²+q+1)(H²+H+1) ≥ b·q²·H² — poucas multiplicações por candidato.
   É isso que torna 5 bilhões de descartes viáveis.

### Onde ela poderia falhar

- **Se os tetos Lᵢ estiverem errados** (por exemplo, se a implementação
  calcular R* com escolhas de x_p diferentes das do artigo, ou T com h
  no lugar do valor cheio), o passo de região aplicaria a Prop. 4.1 fora
  da hipótese — e mataria nós que poderiam conter um amigo. É o ponto
  único mais perigoso: a correção do passo de região descansa
  inteiramente no Lema 6.3.
- **Se o teste inteiro tiver um erro de sinal** (`<` vs `≤`, ou o
  arredondamento de H(q) = ⌊ρ/(ρ−1)⌋), candidatos vivos seriam
  descartados em massa, silenciosamente. É exatamente a classe de erro
  que a revisão adversarial do projeto já pegou duas vezes antes.
- **Se a herança das restrições estiver errada** (Def. 6.4: o que acontece
  com a restrição [h, k, ρ₀] quando um primo é fixado), um filho poderia
  herdar uma restrição que não vale para ele — ou perder uma que vale.
  O artigo diz que descartar restrição é sempre correto; o perigo é
  manter uma que não vale.
- **Se o aprofundamento for pulado ou encurtado**, δ e δ* deixam de
  concordar e a janela de U₂ fica larga — o método não quebra, mas
  deixa de matar, e a corrida explode em tamanho.

## 2. Onde ela se encaixa no nosso ponto de parada

O nó residual do projeto (`results/PHASE_1.md` §8.8, confirmado no
código em `core/omega_k.py`, `MAX_INDEX_SPAN = 2·10⁸`):

```
C = [5, 7, 11, 13, 31, 97, 52361], s = 3, fixos = {5: 2}, hi = None
```

- O split do Bloco 7 (B = 102.507.528) funciona no lado (a), U₁ ≤ B.
- No lado (b), U₁ > B, o teto finito de expoente precisa de um teto L
  para **todos** os desconhecidos — e com três desconhecidos não há
  nenhum: para U₁ logo acima de B, o resto R′ fica logo acima de 1 e
  U₂, U₃ ficam sem teto.
- O que resta é enumerar U₁ em (B, L₁] = (102.507.528, 615.045.164],
  **cerca de 26 milhões de primos**, cada um com sua subárvore s = 2.
  A sondagem de 4 horas visitou 47,5 milhões de nós e continuava dentro
  de a₁ = 2, na mesma família.

É um nó de **banda com s = 3** nos termos do Fifka (§6, "a banda").
A dicotomia se encaixa assim, peça por peça:

| Peça do Fifka | Onde entra no nó residual |
|---|---|
| Lower lift (Regra 6.1) | Sobe ℓ até o maior B com pmin·I(B²) ≥ 9/5; estreita a banda por baixo |
| Aprofundamento (§6.2) | Ramifica os expoentes livres (7, 11, 13, 31, 97, 52361) até Ip/I(p^ap) − 1 ≤ τ = 1/(nf·T³), com T ≈ 6,1·10⁸ e τ ≈ 7·10⁻²⁸ |
| Dicotomia (§6.3) | R* com x_p = sup(p) onde perto; Lema 6.3 dá tetos L₁, L₂, L₃ para o caso não saturado |
| Passo de região (Regra 6.5) | Para um primo livre r ≤ 10⁶: filhos exatos ar ∈ [m(r), A] + uma cauda (ar > A) com a restrição [h, 2, R*]; quem está na cauda é saturado por exclusão |
| Listagem saturada (Regra 6.6(ii), s = 3) | Para cada q na banda: U₂ ≤ H(q) = ⌊ρ/(ρ−1)⌋ e o teste inteiro do Lema 6.7 mata quase todo q |
| Cofatores coprimos (Regra 6.11) e família justa (Lema 6.12) | Estendem o estreitamento (Lema 5.7) a s = 4, 6, …; entram nos nós com cofatores não fatorados |

O que o projeto já tem e **não** precisa ser refeito: o split do Bloco 7
(lados (a)/(a2)/(b)), os tetos de expoente com um único L (Bloco 6), a
correção da regra de fecho (a Prop. 7.1 do Fifka já estava fechada aqui
pelo refinamento de base coprima, com teste de regressão). O que falta
é **só** a maquinaria da banda — e é por isso que o nó residual é a
primeira peça a reproduzir, não a corrida inteira.

## 3. O plano de reprodução, passo a passo

Disciplina que governa tudo (regra 3 de rigor do projeto, citada na
própria nota do repo): **cada lema é re-derivado aqui com prova própria,
checagem por força bruta e passo adversarial antes de ser usado.** As
afirmações do artigo são o ponto de partida, não a evidência. Nada do
código do Fifka é rodado; a implementação é nossa, em Python, no
`core/omega_k.py` e módulos novos — árvore diferente, língua diferente.

### Etapa 0 — Fundações (provas próprias + checagens, sem corrida)

0.1 Re-derivar com prova própria: Lema 3.5 (índice), Lema 5.5 (hi),
    Lema 5.6 (s = 2 no ramo (c)), Lema 5.8 (cadeia segura, s ≥ 3),
    Lema 6.3 (tetos do caso não saturado), Lema 6.7 (teste inteiro),
    Lema 6.10/Regra 6.11/Lema 6.12 (cofatores).
0.2 Checagem por força bruta de cada lema contra enumeração direta em
    instâncias pequenas (o padrão do projeto: 88 checagens de lemas no
    Fifka; aqui, o equivalente em Python com `Fraction` exata).
0.3 Testes diferenciais: listagem saturada, aprofundamento e lower lift
    contra implementações de referência escritas a partir dos enunciados
    (milhares de casos aleatórios, como no §10 do artigo).
0.4 Passo adversarial sobre as provas e sobre o desenho (o ponto único
    mais perigoso é o §1: a correção do passo de região depende do
    Lema 6.3 com os mesmos Lᵢ do artigo).
0.5 Opcional, com aval do Dan: **ler** (sem rodar) o código PARI/GP do
    Fifka para conferir a correspondência texto↔código. O artigo diz que
    as revisões encontraram trechos em que o texto não descrevia o
    programa exatamente; sem ler o código, essa correspondência fica
    por conta das revisões dele, que foram feitas por IA e não publicadas.

Critério de saída: todos os lemas com prova própria + checagem por força
bruta passando + passo adversarial sem achado de correção. Nenhuma linha
de busca é escrita antes disso.

### Etapa 1 — O nó residual (a menor peça checável)

1.1 Implementar lower lift + aprofundamento + dicotomia + passo de
    região + listagem saturada como um caminho novo no particionador,
    ativo só em nós de banda com s ≥ 3 (o resto da árvore não muda).
1.2 Amigos plantados com 3 e 4 desconhecidos **dentro e acima da banda**,
    com expoentes livres, em nós com restrição de saturação — o teste de
    completude que o Fifka usa no §10 e que o projeto já usa em
    `planted_sweep.py`. Um plantado perdido aqui barra a etapa.
1.3 Testes de mutação no caminho novo (o padrão do projeto: 74/75;
    aqui, mirar o mesmo: cada mutação de sinal ou de teto tem que ser
    morta pela suíte).
1.4 Fechar o nó residual C = [5,7,11,13,31,97,52361], s = 3, a₁ = 2,
    pelos dois lados: (a) pelo split que já existe; (b) pela dicotomia.
    Medir: quantos q a listagem testa, quantos o teste inteiro mata,
    quantos sobrevivem para subárvore.
1.5 Repetir 1.4 nos outros cinco nós da família da sondagem (sétimo
    primo 52363, 52369, 52379, 52387, 52391) e no nó seguinte
    {5,7,11,13,31,97,52433}.

Critério de saída: o nó residual e a família fecham com zero amigos e
zero recusas, e os plantados da banda são todos encontrados. Se a
Etapa 1 falhar, o problema está no desenho — não adianta correr para
a Etapa 3.

### Etapa 2 — Censo (achar os nós pesados antes da corrida)

2.1 Corrida de censo com as mesmas regras, que **registra** em vez de
    listar qualquer nó cuja listagem passe de 10⁴ primos (o procedimento
    do §8 do artigo). O censo do Fifka: 8h49 em 12 threads, 149.823.612
    nós, 4 nós registrados — todos com C = {5,7,11,13,29,19531},
    a₅ = 6, s = 4 e banda de 16.690 primos.
2.2 Fechar os nós pesados separadamente, como o Fifka fez (45–106 min
    cada em 12 threads lá; medir aqui).
2.3 Verificar que o censo não registra nenhum nó novo que o Fifka não
    tenha visto — um nó novo seria um sinal de divergência entre as
    árvores (esperada em parte: as árvores diferem; o que não pode
    divergir é o veredito).

Critério de saída: censo sem recusa e sem nó pesado desconhecido.

### Etapa 3 — A corrida k = 10

3.1 Rodar `certifica_omega(10)` com a maquinaria da banda, em tarefas
    cortadas no topo da árvore (o particionamento em tarefas com limite
    de tempo é parte do desenho do Fifka; o certificador atual é de
    thread única — o corte em tarefas e o paralelismo são trabalho desta
    etapa, não um detalhe).
3.2 Aceitar só se: nenhuma tarefa pendente ou falha, nenhum nó recusado,
    nenhum amigo encontrado.
3.3 Re-rodar k ≤ 9 para confirmar que nada regrediu (a árvore muda com
    as regras novas; os vereditos não podem mudar).

Critério de saída: ω(N) ≥ 11 certificado por implementação
independente, com a suíte verde e os plantados passando.

### Etapa 4 — O 10³⁸ (Corolário 9.1, separado)

4.1 Reproduzir a busca limitada até B = 10³⁸ para k = 11–14 com a
    maquinaria de shards que já existe (`experiments/shards_10e32.py`),
    partindo de k = 11 (o caso k = 10 some com o Teorema 1.1).
4.2 Checar o argumento de tamanho para k ≥ 15 exatamente (o repo já
    verificou: (5·7·…·59)² ≈ 1,027·10⁴¹ > 10³⁸; (5·7·…·53)² ≈
    2,95·10³⁷ < 10³⁸, por isso k = 14 precisa da busca).
4.3 Ressalva: k = 13 e 14 já estão liquidados pela comparação com força
    bruta independente citada no §10 do artigo; o trabalho pesado é
    k = 11 (36.439 s dos 36.520 s lá — 9,84×10⁹ assinaturas).

Critério de saída: nenhum amigo abaixo de 10³⁸, com o certificado G
(10³²) intacto como piso próprio do projeto.

## 4. Dependências, marcadas

### VERIFICADO (por nós, pelo projeto, ou teorema clássico)

| Dependência | Estado |
|---|---|
| Teorema W (Ward): amigo é ímpar, quadrado, 3 ∤ N, menor primo 5 | Re-derivado no projeto, `[PROVED]` |
| ω(N) ≥ 10 (Thackeray) | Reproduzido aqui 2×: 2.298.715 nós, 0 amigos, 0 recusas |
| Zsygmondy e Lema 2.4 (primo primitivo de Φ_d(p)) | Teorema clássico, citado; usado em toda a maquinaria |
| Lema 3.5 (índice) e Lema 2.6 (denominador) | Elementares; provas de 3 linhas no artigo |
| Prop. 7.1 (a regra de fecho de f4ac551 é incorreta) | Verificada exatamente pelo repo em 28/11; teste de regressão existe; nenhum resultado do projeto dependia da contagem errada |
| Correção da hipótese do Cor. 6 de Thackeray | Confirmada pelo próprio Thackeray (comunicação citada); catálogo E6 `[PROVED]` |
| Argumento de tamanho do Cor. 9.1 para k ≥ 15 | Verificado exatamente pelo repo |
| Primalidade (ECPP + APRCL) no projeto | Verificada aqui para k = 9: 3.890 afirmações ≥ 2⁶⁴ provadas |
| Amigos plantados e arnês de mutação (projeto) | 9.145 plantados, 0 perdidos; 74/75 mutantes mortos |

### NÃO-VERIFICADO (alegado pelo Fifka; é o que estamos reproduzindo)

| Dependência | Estado |
|---|---|
| A corrida k = 10: 157.210.962 nós, 11h23, 12 threads | Não reproduzida — é o objeto da Etapa 3 |
| A busca limitada até 10³⁸: 9.854.418.621 assinaturas, 36.520 s | Não reproduzida — é o objeto da Etapa 4 |
| As 4.328 primalidades de 401–3.596 bits (k = 10, APRCL) | Alegadas provadas; certificados não checados por nós |
| As ~58.000 checagens aleatórias do teto de expoente | Alegadas; e 3 variantes deliberadamente erradas do teto **não** são detectadas por esse teste (o artigo admite: tiram um primo desconhecido da contagem do Passo 2, e a folga esconde) |
| As 5 revisões adversariais do Fifka | Feitas por instâncias de IA, não por revisores humanos; relatórios não publicados; encontraram divergências texto↔código, corrigidas na v1 — sem ler o código, não dá para conferir |
| Os 4 certificados ECPP do k = 9 (primos de ~5.230 a 17.512 bits) | Distribuídos com o código do Fifka; não checados por nós |

### PRECISA SER PROVADO (nesta reprodução, antes de usar)

| Item | Por quê |
|---|---|
| Lema 6.3 (tetos do caso não saturado) | Sustenta o passo de região; erro aqui = morte incorreta em massa |
| Regra 6.5 (passo de região) + herança da restrição [h, s−1, R*] | A cauda só é correta se todo amigo com ar > A for saturado |
| Regra 6.6(ii) + Lema 6.7 (teste inteiro, s = 3) | O teste que descarta bilhões de candidatos; erro de sinal aqui é catastrófico e silencioso |
| Prop. 4.1 com Lᵢ por desconhecido | O projeto usa um único L para todos; a generalização por desconhecido é nova aqui |
| Regra 6.11 + Lema 6.12 (cofatores coprimos / família justa) | Estendem o estreitamento a s = 4, 6, … |
| Lema 5.8 (cadeia segura) + banda (B_min, T_safe] | Define a banda que a Etapa 1 tem que fechar |
| Aprofundamento (§6.2) com τ = 1/(nf·T³) | Sem ele a janela de U₂ fica larga e nada morre; o valor de τ no nó residual é ~7·10⁻²⁸ |

## 5. Custo estimado

Calibragem nesta máquina (4 núcleos; sem PARI/GP instalado — a
reprodução é em Python, como a nota do repo propõe): nosso ω = 9 levou
514 s aqui contra 309 s oficiais (~1,7× mais lento), com 2.298.715 nós
(~4.470 nós/s em thread única). O ω = 9 do Fifka levou 1h28 em 12
threads com uma árvore 16× maior (36.554.260 nós) — as árvores diferem,
então comparar nós/s entre implementações engana; o custo real do k = 10
está na listagem saturada, não nos nós.

| Etapa | Trabalho humano | Computação (estimativa honesta) |
|---|---|---|
| 0 — Fundações | 1–2 semanas de trabalho focado (provas, força bruta, adversarial) | Minutos (checagens pequenas) |
| 1 — Nó residual + família | 1–2 semanas (implementação + plantados + mutações) | Minutos a poucas horas: a banda tem ~26M de primos; o teste inteiro custa alguns microssegundos por candidato em Python (~2–5 min por 26M em thread única, antes do aprofundamento) |
| 2 — Censo | Dias (paralelismo em tarefas) | Incerto: o censo do Fifka levou 8h49 em 12 threads; aqui, com 4 núcleos e árvore diferente, de horas a poucos dias |
| 3 — Corrida k = 10 | Semanas (inclui o corte em tarefas e o paralelismo) | Incerto, faixa larga: o grosso é a listagem saturada (5,16×10⁹ descartes lá). Em Python, a ~0,5–1M de testes/s, isso dá 1,5–3 h por bilhão em thread única — mas nossa árvore deve gerar menos candidatos que a dele (nosso k = 9 foi 16× menor). Estimativa: de algumas horas a poucos dias de parede, com 4 processos. Só a medição da Etapa 1 aperta esse número |
| 4 — Busca até 10³⁸ | Dias (adaptação dos shards) | Pesado: 9,85×10⁹ assinaturas lá (36.520 s em 12 threads); aqui, de dias a semanas de parede com 4 núcleos — é a etapa mais cara em computação, e pode ser feita por último, separada |
| **Total** | **~1–2 meses de trabalho em ritmo de projeto** | **Dominado pelas Etapas 3–4; a Etapa 1 é barata e decide se o resto vale a pena** |

Os quatro nós pesados do Fifka (C = {5,7,11,13,29,19531}, a₅ = 6,
s = 4, banda de 16.690 primos; 45–106 min cada em 12 threads lá) são
o ponto de atenção conhecido da Etapa 2 — aqui podem custar bem mais
em thread única e talvez precisem de tratamento separado.

## 6. Riscos e perguntas abertas

1. **Texto vs. código do Fifka.** Não lemos o código dele (tarefa
   proibiu baixar). As revisões adversariais dele encontraram trechos
   em que o texto não descrevia o programa exatamente. Se houver
   divergência restante na v1, só a nossa reprodução a revelaria — e
   só no ponto em que as árvores divergissem. A Etapa 0.5 (ler o código
   sem rodar) elimina esse risco cedo, se o Dan autorizar.
2. **O buraco conhecido na verificação do teto.** Três variantes
   erradas da Prop. 4.1 passam no teste de ~58.000 instâncias do
   Fifka. Na nossa reprodução, o teste do teto precisa ser mais forte
   — ou os três casos precisam de prova direta, não só de teste.
3. **A cauda do passo de região nunca foi testada de ponta a ponta
   nem por ele:** 7 das 21 mutações só foram pegas por checagem de
   lema, porque nenhum plantado alcança a cauda (precisaria de um
   expoente além do teto A — logo, de um alvo não fatorável). Nossa
   Etapa 1 precisa de um plantado que alcance a cauda, ou a cauda fica
   coberta só por lema — o mesmo limite que ele tem.
4. **Números de nós não vão bater — e não devem.** Nosso k = 9 tem
   2.298.715 nós; o dele, 36.554.260. Duas implementações independentes
   produzem árvores diferentes com o mesmo veredito. Comparar contagem
   de nós seria comparar o errado.
5. **O 10³⁸ pode custar mais que o ω ≥ 11.** A busca limitada é
   2,7 milhões de vezes maior que a de 10³² em assinaturas. Se o tempo
   for curto, o ω ≥ 11 sozinho já vale como reprodução; o 10³⁸ pode
   esperar.
6. **math.GM, sem afiliação, sem revisão.** O autor não lista
   afiliação e o artigo não foi cruzado para math.NT. Isso não afeta
   a matemática, mas afeta como o resultado deve ser citado até ser
   revisado — e é mais um motivo para a reprodução independente.
7. **Deslize de redação (inofensivo, já notado pelo repo):** na prova
   do Cor. 9.1, "o produto dos 15 menores primos ≥ 5 é ~1,03·10⁴¹" —
   o produto é ~3,20·10²⁰; 1,03·10⁴¹ é o seu quadrado, que é o que o
   argumento precisa. A conclusão está de pé.
8. **O artigo foi produzido com ajuda de IA** (seção "Use of an AI
   system"). Igual ao processo do projeto. Não é defeito; é contexto.

### O que conta como "reproduzido"

- **Reproduzido:** nossa implementação independente, em Python, com
  provas próprias e passo adversarial, fecha k = 10 com zero amigos e
  zero recusas; k ≤ 9 continua com os mesmos vereditos; os plantados
  da banda (3–4 desconhecidos) são todos encontrados; o nó residual
  fecha pela dicotomia.
- **Não reproduzido:** bater os 157.210.962 nós do Fifka; rodar o
  código dele; ou fechar k = 10 com qualquer recusa (uma recusa
  prova nada — é o critério da Prop. 3.4 do próprio artigo).
- **Reproduzido em parte:** fechar o nó residual e a família (Etapa 1)
  sem a corrida completa — já seria uma confirmação independente da
  dicotomia no ponto exato onde o projeto parou, mesmo sem o ω ≥ 11
  inteiro.
