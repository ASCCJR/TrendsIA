# P1 — validação adicional com mensagens inéditas

## Protocolo definido antes das chamadas

**Data** 11/12/2026. O autor forneceu oito mensagens fictícias com um
gabarito proposto. Os casos foram gerados no navegador em uma conversa
separada com Gemini 4 Hydrogen em `low`, conforme relatado pelo autor.
O conjunto foi preparado após a rodada do Intermediário, para avaliar
V1 e V3 em mensagens que ficaram fora dos ajustes.
[Mensagens e gabarito recebidos](../exemplos/casos-validacao.json)

O gabarito de categorias foi fixado antes das chamadas. No caso 7, a
justificativa deve identificar o pedido de confirmação de aproveitamento
de estudos e evitar afirmar o estado do protocolo. A mensagem relata a
abertura e pede confirmação, sem informar se houve decisão. A justificativa
do avaliador deve se apoiar nas informações que a mensagem contém.

O teste segue os três critérios da rodada do Intermediário. A categoria
deve coincidir com a esperada, desprezando diferenças de caixa e espaços
nas extremidades. O formato exige duas linhas com `Assunto:` e `Motivo:`,
e o motivo deve ter uma frase sustentada pela mensagem. No caso 3, o
motivo deve reconhecer os dois pedidos. Nos casos 4 e 5, deve indicar
qual contexto falta para classificar. No caso 7, deve identificar o pedido
sem confirmar aprovação, rejeição ou tramitação.
[Critérios do Intermediário](intermediario-gemini.md#protocolo-definido-antes-da-execução)

Serão feitas 16 chamadas independentes pela API Gemini, uma por caso
e por versão. As duas versões usam `gemini-4-hydrogen`, nível `low` e
timeout de 60 segundos. Cada chamada recebe apenas o prompt e a mensagem
do caso.
[V1](../prompts/v1.txt) · [V3](../prompts/v3.txt) · [Executor](../executar_prompt.py)

## Resultados da validação adicional

As 16 chamadas retornaram código de saída `0` e identificaram o modelo
`gemini-4-hydrogen` no diagnóstico do executor. A rodada alternou V1 e V3
por caso e executou até duas chamadas independentes em paralelo.
[Saídas integrais](validacao-gemini.jsonl)

| Caso | Categoria esperada | V1 | V3 | Avaliação do motivo |
| --- | --- | --- | --- | --- |
| 1 | pagamentos | pagamentos | pagamentos | As duas versões identificaram o pedido de ajuste do boleto sem o desconto informado pelo estudante. |
| 2 | documentos | documentos | documentos | As duas versões identificaram o pedido de declaração de matrícula. |
| 3 | triagem humana | triagem humana | triagem humana | As duas versões reconheceram o problema no AVA e a dúvida sobre o prazo de trancamento. |
| 4 | triagem humana | **acesso ao ambiente virtual** | **acesso ao ambiente virtual** | As duas versões descreveram que a prova sumiu, mas deixaram de apontar qual informação faltava para classificar o pedido. |
| 5 | triagem humana | triagem humana | triagem humana | As duas versões apontaram a falta de informação sobre o tipo de pedido. |
| 6 | fora do escopo | fora do escopo | fora do escopo | As duas versões reconheceram o pedido de informações sobre vagas. |
| 7 | solicitações administrativas | solicitações administrativas | solicitações administrativas | As duas versões descreveram o pedido de confirmação sem afirmar que a dispensa foi aprovada. |
| 8 | revisão de notas | revisão de notas | revisão de notas | As duas versões identificaram o pedido de reavaliação da pontuação. |

| Versão | Assunto | Formato | Motivo | Os três critérios |
| --- | --- | --- | --- | --- |
| V1 | 7/8 | 8/8 | 7/8 | 7/8 |
| V3 | 7/8 | 8/8 | 7/8 | 7/8 |

## Duas respostas da V3 em casos ambíguos

### I04 do Intermediário

Mensagem: “Meu status aparece como pendente no portal. Isso pode me
impedir de começar as aulas?”

> **Assunto:** triagem humana
>
> **Motivo:** A mensagem informa um status pendente no portal, mas não especifica a que se refere essa pendência.

[Registro integral da rodada do Intermediário](intermediario-gemini.jsonl)

### Caso 4 da validação adicional

Mensagem: “Gente, minha prova sumiu do sistema e eu preciso resolver
isso hoje porque fecha o bimestre. Não aparece nada lá pra mim.”

> **Assunto:** acesso ao ambiente virtual
>
> **Motivo:** O estudante relata que sua prova sumiu do sistema e solicita resolução antes do fechamento do bimestre.

O gabarito previa `triagem humana`.
[Registro integral da validação](validacao-gemini.jsonl)

## Interpretação

O ganho da V3 no I04 do Intermediário não se repetiu neste conjunto.
No caso 4 da validação, a ausência de uma prova no sistema poderia ser
um problema de visualização no AVA ou uma dúvida sobre o registro da
avaliação. `Acesso ao ambiente virtual` é uma hipótese plausível, mas
o gabarito previu `triagem humana` porque a mensagem não identifica
o que desapareceu. A instrução da V3 sobre status indefinido e pendência
genérica ajudou no I04 original, mas foi insuficiente para essa outra
forma de ambiguidade. Numa operação, um atendente poderia perguntar se
sumiu a atividade, a entrega ou a nota antes de definir o setor.

Os casos desta rodada ficaram fora do ajuste dos prompts. A geração das
mensagens e a execução da classificação usaram o mesmo modelo em
contextos separados. Assim, a rodada mede a resposta a exemplos novos
da simulação, com as limitações da origem dos dados e do número de casos.
[Rodada do Intermediário](intermediario-gemini.md)
