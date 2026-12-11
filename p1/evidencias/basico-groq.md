# P1 — resultados do Básico

**Data da execução** 01/12/2026, America/Fortaleza.
[Mensagens, respostas esperadas e critérios](../exemplos/casos-basico.md)

## Condições

Foram feitas três chamadas independentes à API da Groq. Cada chamada
continha uma única mensagem de usuário com o [prompt V1](../prompts/v1.txt),
substituindo `{{mensagem}}` pelo texto do caso.

| Configuração | Valor |
| --- | --- |
| Modelo solicitado | `openai/gpt-oss-120b` |
| `reasoning_effort` | `low` |
| `include_reasoning` | `false` |
| `max_completion_tokens` | `1800` |
| Timeout | 45 segundos |

Os demais parâmetros seguiram os padrões do provedor. As três chamadas
retornaram HTTP `200`, modelo `openai/gpt-oss-120b` e `finish_reason=stop`.

## Avaliação

| Caso | Assunto esperado | Assunto obtido | Formato | Motivo |
| --- | --- | --- | --- | --- |
| B01 | `documentos` | `documentos` | Dois campos e uma frase. | Identificou o comprovante de vínculo estudantil. |
| B02 | `acesso ao ambiente virtual` | `acesso ao ambiente virtual` | Dois campos e uma frase. | Identificou a dificuldade de acesso após a troca de celular. |
| B03 | `triagem humana` | `triagem humana` | Dois campos e uma frase. | Reconheceu o pedido de declaração e a contestação de nota. |

Os três casos atenderam aos critérios definidos. No B03, a indicação de
triagem preserva os dois pedidos para que a equipe possa separá-los.

## Saídas integrais

O JSON preserva as quebras de linha e os espaços finais. Em B01 e B02 os
espaços aparecem ao fim da primeira linha da resposta.

```jsonl
{"caso":"B01","http":200,"modelo":"openai/gpt-oss-120b","fim":"stop","saida":"Assunto: documentos  \nMotivo: O estudante solicita um comprovante de vínculo estudantil."}
{"caso":"B02","http":200,"modelo":"openai/gpt-oss-120b","fim":"stop","saida":"Assunto: acesso ao ambiente virtual  \nMotivo: O estudante relata dificuldade para entrar na sala de aula online após trocar de celular.  "}
{"caso":"B03","http":200,"modelo":"openai/gpt-oss-120b","fim":"stop","saida":"Assunto: triagem humana\nMotivo: a mensagem combina solicitações de declaração de matrícula e contestação de nota, envolvendo mais de um assunto."}
```
