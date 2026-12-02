# Testes de mutação — Etapa 1 (caminho novo: banda / teto forte D1 / fecho / certifier)

Data: 2026-12-01. Baseline antes das mutações: 4/4 OK (`run_all.py`).
Cada mutação foi aplicada sozinha, a suíte rodada, e revertida.
Verificação final: nenhum marcador `MUTACAO` restante; suíte 4/4 OK
nos arquivos atuais. (Nota: durante a sessão `cert.py` recebeu de
outra origem um fallback s=1/s=2 para R≤1 com hi — não é mutação
minha; as mutações 3/3b/4 foram medidas na versão anterior, cujas
linhas mutadas são idênticas às atuais.)

| # | Mutação | Detectada? | Teste que pegou | Observação |
|---|---------|------------|-----------------|------------|
| 1 | `H(q)` piso − 1 (`H_de_q`, `nucleo.py`) | SIM | `test_nucleo.py` | Diferencial inteiro×frações: 3077 divergências no exaustivo. |
| 2 | Teto literal do §10 em vez do generalizado `A_tau` (`teto_expoente`, `prop41.py`: `P={3}`, `c_r=1 se r=5`) | SIM | `test_prop41.py` (+ `test_cert.py`) | Força bruta: teto violado 1165× em 1175. O literal também faz `test_cert.py` perder o amigo do teste 5.5(ii). |
| 3 | Reverter a correção do Lema 5.5(ii): matar pelo κ em vez de rodar R2 (sítio do R2, `_certifica_interno`, `cert.py`: nó s=0 com `hi`/`restricao` morre sem busca exata) | NÃO (FURO) | — | Nenhum teste chega a R2 com κ: o teste 6 (regressão 5.5(ii)) resolve via s=1 direto; nenhum teste constrói nó com `restricao`. Sonda 3b (mesmo kill no ramo `pins`, filho s'=0 sob κ): também NÃO detectada, 4/4 OK. |
| 4 | τ = 1/(nf·T²) em vez de 1/(nf·T³) (`aprofundar`, `cert.py`) | NÃO (FURO) | — | `aprofundar` nunca é chamado pela suíte (0 chamadas nos cenários de `test_cert.py`; o teste s=3 usa enumeração direta). E, pela Etapa 0 §6.2(c), τ maior é só perda de eficácia, não de correção: a janela de U₂ alarga para O(1) e a listagem explode — nenhum teste veria resposta errada, só custo maior. |
| 5 | Inverter a desigualdade do teste inteiro (`teste_inteiro`, `nucleo.py`: `>=` → `>`) | NÃO (FURO) | — | Dois motivos: (a) a listagem saturada nunca roda na suíte (0 chamadas; banda não exercida); (b) `>=` vs `>` só difere na igualdade exata `p_min·I(q²)·I(H²) = alvo`, que nunca ocorre nas amostras aleatórias/exaustivas de `test_nucleo.py`. Nota de local: a comparação vive em `nucleo.py`, não em `cert.py`. |

## Adendo (Etapa 1, mesma data, após a entrega inicial)

**Furo nº 3 FECHADO.** Investigação posterior mostrou que a correção
do Lema 5.5(ii) estava INCOMPLETA no `cert.py`: o passo 2 de
`_certifica_interno` rodava a busca exata R2 ignorando κ, mas o
passo 1 (`_kill_hi`) matava todo nó s=0 com hi definido antes de
R2 rodar — perdendo amigos (confirmado: N = 5²·7²·11² = 148225 com
hi=7 morria em `mortos_hi`; sem hi, R2 o encontra). Correção:
`_kill_hi` retorna False para s=0 (hi é vácuo sem desconhecidos).
Teste 7 em `testes/test_cert.py` (s=0 com hi e com κ, amigo
plantado 148225) cobre o sítio: revertendo a correção, o teste
falha com 2 FALHAS (amigo perdido nos dois casos); com a correção,
`test_cert.py` OK. M3 passa a DETECTADA.

Furos restantes: nº 4 (τ — perda só de eficácia, não de correção;
nenhum teste chama `aprofundar`) e nº 5 (teste inteiro — a listagem
saturada nunca roda na suíte; a igualdade exata nunca ocorre nas
amostras). Ambos exigem um teste que force a banda; o nó residual
lado (b), quando fechar, é o candidato natural.

## Resumo

- 5 mutações (6 execuções, contando a sonda 3b); detectadas: 2 (nº 1, 2); furos: 3 (nº 3, 4, 5).
- Furo mais grave: **nº 3** — a correção do Lema 5.5(ii) (achado 1 da Etapa 0, falso como escrito) pode ser revertida silenciosamente: a suíte não cobre o caminho pins→s'=0 sob κ nem R2 sob κ. O teste de regressão existente (teste 6) só cobre a nitidez de 5.5(i) via s=1, não o sítio da reversão.
- Causa comum dos furos 3–5: a maquinaria da banda (`aprofundar` / `passo_regiao` / `listagem_saturada`) e a busca exata R2 têm **0 chamadas** na suíte (medido por contagem nos cenários de `test_cert.py`). Recomendação: um teste que force a banda (nó quase-justo s≥3 com T grande, ou o próprio nó residual em versão reduzida) e um teste que pine todos os desconhecidos sob κ com um amigo plantado.
