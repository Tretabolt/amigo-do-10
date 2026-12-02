# Estado atual da pesquisa — 10 é solitário? (ponto de partida)

Confirmado em 2026-12-01 por Alice, com o código do solitary10 rodado aqui
(repo `caioross/solitary10`, commit `4ee5268`, clone em `~/workspace/solitary10`).

## A pergunta

Existe algum número N diferente de 10 com o mesmo índice de abundância,
I(N) = σ(N)/N = 9/5? Se não existir, o 10 é **solitário**.
**Resposta: segue em aberto.** Nenhum amigo foi encontrado e não há prova
de que não exista.

## O piso certificado (verificado por nós, aqui)

- **ω(N) ≥ 10** (teorema de Thackeray, reproduzido): nenhum amigo tem 9 ou
  menos primos distintos. Reprodução medida aqui: **2.298.715 nós, 22.653
  divisões, 201 conjuntos com primo grande, 44.403 ramificações, zero
  amigos, zero recusas** — em 8m34s, e repetido uma segunda vez com o
  mesmo número nó por nó.
- **Menor amigo, se existir, maior que 10³²** — certificado, 100× melhor
  que o 10³⁰ não certificado da literatura (34,5 milhões de igualdades
  exatas testadas).
- **Primalidade provada:** 3.890 afirmações ≥ 2⁶⁴ — 1.191 por método
  determinístico direto e 2.699 por certificados ECPP verificados
  (10m30s, exit 0). O certificado do ω = 9 não depende mais do teste
  probabilístico do sympy.
- **Sanidade do certificador:** suíte 604 testes passando, 15 pulados,
  zero falhas; 9.145 amigos plantados encontrados, nenhum perdido;
  arnês de mutação 74/75 (o sobrevivente é documentado e esperado).
- **Corrigenda:** sete defeitos em cinco artigos recentes, submetida em
  29/11/2026 ao *Annals of the West University of Timișoara*.

## A fronteira (onde a pesquisa para)

- **ω = 10 não foi fechado por este método:** ele fecha nós quase-justos
  com no máximo dois primos desconhecidos, e o ω = 10 precisa de três.
  Nó residual: C = {5, 7, 11, 13, 31, 97, 52361}, s = 3, ~26 milhões de
  valores do menor desconhecido para enumerar.
- **Fifka (arXiv:2611.28126, preprint, não revisado):** fechou o ω = 10
  com a dicotomia de saturação — **ω(N) ≥ 11** (157.210.962 nós, 11h23 em
  12 threads) e **amigo maior que 10³⁸**. O próprio projeto registra que
  falta a reprodução independente.
- **Ward (2008), reprovado no projeto:** amigo é ímpar, quadrado perfeito,
  divisível por 25, com 5 como menor primo.

## Próximo passo natural (não começado)

Reproduzir de forma independente a dicotomia de saturação do Fifka — o
bloco que o próprio projeto propõe como próximo. Uma prova assistida por
computador não revisada vale mais quando uma segunda implementação
independente concorda com ela.

## Ressalvas

- Os 2.699 certificados ECPP foram **verificados** a partir do arquivo
  que acompanha o repo, não gerados do zero (gerar exigiria a flag
  `--generate`, marcada como "muito mais longa").
- A suíte tem um teste a mais passando do que o alegado (619 coletados,
  604 passando, contra 618/603) — sem falha, causa não identificada.
- Nada foi modificado fora do clone e nada foi empurrado para o GitHub.
