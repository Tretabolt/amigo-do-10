# Checagens da Etapa 0 — reprodução de Fifka, ω(N) ≥ 11

Checagem por força bruta, passo adversarial e testes diferenciais dos
lemas da banda (artigo arXiv:2611.28126 v1), a partir dos **enunciados**
(não das provas). Tudo em Python, aritmética exata (`int`/`Fraction`;
`sympy` só para primalidade/fatoração de inteiros pequenos).

## Como rodar

```bash
cd ~/workspace/fifka-reproducao/etapa0/checks
python3 run_all.py            # tudo (alguns minutos)
python3 check_lemma35.py      # um script sozinho
```

Cada script imprime cobertura exata e resultado, e sai com código 0 se
passou e 1 se houve falha. Requer Python ≥ 3.10 e `sympy`.

## O que cada script cobre

| Script | Conteúdo |
|---|---|
| `check_lemma35.py` | Lema 3.5 (índice): (a) em 4000 N0 × 2 variantes de pmin; (b) exaustivo V≤20 + 20000 aleatórios; Obs. 3.6 |
| `check_lemma55.py` | Lema 5.5 (hi): (i) exaustivo; monotonicidade; (ii) simulação de pins; **(ii) 2ª frase FALHA — contraexemplo N0=5²·7²** |
| `check_lemma56.py` | Lema 5.6 (s=2): nós pequenos, pares (U1,U2) com sup(U1)sup(U2)>R |
| `check_lemma58.py` | Lema 5.8 (cadeia segura): tuplas com η>0; T_safe e banda do nó residual |
| `check_lemma63.py` | Lema 6.3 (tetos L_i): N0 pequenos, s=3,4, alvo generalizado τ0=I(N0); passo (6.1) e indução |
| `check_lemma67.py` | Lema 6.7 (teste inteiro): 6000 pares aleatórios + exaustivo q≤100; bordas d=0, d=1 |
| `check_cofactors.py` | Lema 6.10 / Regra 6.11 / Lema 6.12 + números da Prop. 7.1 |
| `check_prop41.py` | Prop. 4.1: teste aleatório (9000 instâncias, protocolo §10) com o teto **generalizado** A_τ (o teste literal é falso em N arbitrário — ver relatório); exaustivo pequeno; teste forte: (D1) refutação direta do Passo 2 com t_i explícitos, (D2) busca end-to-end com (1)+(2') |
| `adversarial.py` | (a) bordas < vs ≤; (b) H(q) com teto vs piso (+ controle piso−1); (c) herança de [h,s−1,R*]; (d) janela de U2 com/sem aprofundamento |
| `differential.py` | (a) listagem saturada, (b) aprofundamento, (c) lower lift — duas implementações independentes cada |

## Convenções

- **Alvo generalizado.** Onde o lema fala de amigos de 10 (τ=9/5), a
  checagem usa N0 arbitrários com τ0=I(N0) (truque da §10 do artigo):
  o lema vale para qualquer alvo, e N0 pequenos são enumeráveis. A
  versão literal (τ=9/5) é o caso particular.
- **Sem código do Fifka.** Nada foi baixado, lido ou rodado do PARI/GP
  dele; nada aqui percorre árvore de busca; nada em
  `~/workspace/solitary10` foi modificado.
- **Resultado principal.** Todos os lemas passam, exceto a 2ª frase do
  Lema 5.5(ii) ("o filho é vazio"), que é falsa como escrita — ver
  `check_lemma55.py` e o relatório `../relatorio-checagens.md`.
