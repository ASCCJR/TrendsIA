# Primeira execução pela API Gemini

**Data** 11/12/2026.

## Caso e resultado esperado

O caso verifica a integração com a API Gemini por meio de uma única
classificação usando o [prompt V1](../prompts/v1.txt).

> Preciso de informações para fazer minha matrícula como aluno novo.

A avaliação seguiu três critérios definidos antes da execução.

- **Assunto** `matrícula`.
- **Formato** duas linhas, com os campos `Assunto:` e `Motivo:`.
- **Motivo** uma frase sustentada pela mensagem, que identifique o pedido
  de informações sobre a matrícula de um aluno novo.

## Execução

A partir da raiz do repositório, com o `.env` configurado para o modelo
`gemini-4-hydrogen` e o nível de raciocínio `low`.

```bash
uv run --env-file .env python p1/executar_prompt.py p1/prompts/v1.txt \
  'Preciso de informações para fazer minha matrícula como aluno novo.'
```

## Resultado observado

A chamada real terminou com código de saída `0`. A API informou o modelo
`gemini-4-hydrogen`. O nível de raciocínio solicitado foi `low`.

```text
Assunto: matrícula
Motivo: O remetente solicita informações para realizar sua matrícula como aluno novo.
```

O resultado atendeu aos três critérios. A categoria foi `matrícula`, os
dois campos vieram no formato pedido e o motivo identificou o pedido de
informação e o contexto de aluno novo. Essa execução verifica o fluxo da
API e a classificação de um pedido único e explícito.
