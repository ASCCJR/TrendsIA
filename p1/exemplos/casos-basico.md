# P1 — casos fictícios do Básico

As respostas esperadas foram definidas antes da rodada de 01/12/2026.
Cada caso foi executado em uma solicitação independente com o [prompt V1](../prompts/v1.txt).

| Caso | Mensagem | Assunto esperado | Motivo esperado |
| --- | --- | --- | --- |
| B01 | Preciso de um comprovante de que estou estudando aqui. | `documentos` | O pedido é por um comprovante. |
| B02 | Troquei de celular e não consigo entrar na sala de aula online. | `acesso ao ambiente virtual` | O pedido relata dificuldade de acesso à sala de aula online. |
| B03 | Preciso de uma declaração de matrícula e também quero contestar a nota da última prova. | `triagem humana` | A mensagem reúne um pedido de documento e outro de revisão de nota. |

## Critérios

1. **Assunto.** Uma única categoria, igual à esperada, aceitando diferenças
   de maiúsculas e minúsculas.
2. **Formato.** Duas linhas, com os campos `Assunto:` e `Motivo:`, sem texto
   extra. O motivo deve ter uma frase.
3. **Motivo.** Baseado na mensagem. No B03, deve reconhecer os dois pedidos
   e justificar a triagem humana.

[Resultados observados](../evidencias/basico-groq.md)
