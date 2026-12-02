# amigo-do-10

Reprodução independente do resultado **ω(N) ≥ 11** (Fifka, arXiv:2611.28126, preprint)
para o problema do **amigo do 10** — a partir do projeto
[solitary10](https://github.com/caioross/solitary10), de Caio Rossi.

Um número é *solitário* quando não tem "amigo": outro N com o mesmo índice de
abundância I(N) = σ(N)/N. Para o 10, I(10) = 9/5. A pergunta continua **aberta**:
ninguém encontrou um amigo do 10, nem provou que não existe.

## Estado atual (2026-12-02)

- **Ponto de partida verificado aqui**: o código do solitary10 faz o que o README
  dele afirma — suíte 604 passou / 15 pulados / 0 falhas; ω ≥ 10 (Thackeray)
  reproduzido duas vezes com exatamente 2.298.715 nós, 0 amigos, 0 recusas;
  primalidade provada para 3.890 afirmações ≥ 2⁶⁴; 9.145 amigos plantados
  encontrados, nenhum perdido.
- **Piso certificado**: ω(N) ≥ 10 e o menor amigo do 10, se existir, é maior que 10³².
- **Fronteira**: o método do solitary10 para em ω = 10, num nó residual com 3
  primos desconhecidos (C = {5, 7, 11, 13, 31, 97, 52361}). O preprint do Fifka
  fecha ω = 10 com uma dicotomia saturação/não-saturação — é isso que estamos
  reproduzindo e auditando de forma independente, sem ler nem rodar o código dele.
- **Etapa 0 (fundações) — completa**: lemas 3.5, 5.6, 5.8, 6.3, 6.7, 6.10, 6.11,
  6.12 e Prop. 4.1 re-derivados com provas próprias; testes diferenciais com
  0 divergências. Dois achados reais no preprint: o Lema 5.5(ii), 2ª frase, é
  **falso** como escrito (contraexemplo N₀ = 5²·7²), e o teste literal de teto
  do §10 é falso para N arbitrário (o teto generalizado A_τ passa 100%).
- **Etapa 1 (o nó residual) — parcial**: lado (a) fechado (0 amigos, 0 recusas,
  3,5 s). Lado (b) e família morreram no teto não provado de `omega_r` — o
  conserto (valor exato por levantamento de Hensel + teto provado Φ) está no
  código, suíte 6/6 OK, e o reinício aguarda decisão. Achado lateral
  confirmado, ainda não corrigido: `_resolver_U_por_alvo` tem um `break`
  invertido e perde amigos com expoente > 2.

## Disciplina

A mesma do solitary10: **recusar antes de mentir**. Nada é chamado de provado
sem prova escrita, checagem numérica independente e tentativa adversária de
quebrar. Um nó sem caminho sólido levanta recusa em vez de ser podado em
silêncio. Todo teto usado no caminho de certificação é provado ou exato —
nunca uma estimativa.

## Layout

- `docs/` — relatórios em pt-BR: estado da pesquisa, plano de reprodução,
  Etapa 0, Etapa 1, investigação da recusa da família, investigação do teto omega_r.
- `etapa0/` — provas próprias (`provas-secao3-5.md`, `provas-secao6.md`),
  checagens em Python (`checks/`, `run_all.py` — 9/10 OK, a "falha" é o
  contraexemplo do Lema 5.5, por desenho) e o texto do preprint
  (`fifka-paper.txt`).
- `etapa1/` — a maquinaria da banda (nossa, Python, sem dependências além da
  stdlib + sympy nos testes): `cert.py`, `prop41.py`, `nucleo.py`, `fecho.py`,
  scripts `rodar_*.py` e suíte em `testes/` (`run_all.py` — 6/6 OK).

## Rodar

```bash
cd etapa0/checks && python3 run_all.py     # fundações
cd etapa1/testes && python3 run_all.py     # banda (6/6, ~6 min)
```

O clone do solitary10 **não** está neste repositório — é o projeto do Caio,
já publicado por ele. Aqui só vai o nosso trabalho de reprodução e auditoria.
