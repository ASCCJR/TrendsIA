# P1 — análise de viabilidade no atendimento estudantil

O projeto avalia onde um LLM pode ajudar no atendimento de uma instituição
de ensino digital. O experimento classifica o assunto de mensagens fictícias.

## Análise e evidências

- Memorando com a análise das funcionalidades, os riscos, os controles
  propostos e a recomendação sobre piloto. [Memorando técnico](MEMORANDO_TECNICO.md)
- [Casos e critérios do Básico](exemplos/casos-basico.md) e [resultados da Groq](evidencias/basico-groq.md),
  com as três saídas originais.
- [Prompt V1](prompts/v1.txt), usado na rodada inicial e no teste de
  integração com a API Gemini.

## Executar um prompt

Execute os comandos a partir da raiz do `TrendsIA`. Use Python 3.12 ou posterior
e `uv` para carregar o `.env`. O script usa a biblioteca padrão do Python.

1. Preencha `GEMINI_API_KEY` no `.env` da raiz, com a chave do seu projeto
   no Google AI Studio. Se ainda precisar criar o arquivo, copie o
   [`.env.example` da raiz](../.env.example). [Chaves da API Gemini](https://aistudio.google.com/docs/api-key)
2. Ajuste `GEMINI_MODEL` e `GEMINI_THINKING_LEVEL` se quiser outra configuração.
   O exemplo usa Gemini 4 Hydrogen com raciocínio `low`.
3. Rode o comando com um arquivo de prompt e uma mensagem fictícia.

```bash
uv run --env-file .env python p1/executar_prompt.py p1/prompts/v1.txt \
  'Preciso de informações para fazer minha matrícula como aluno novo.'
```

O script substitui `{{mensagem}}` pelo texto do caso e envia uma solicitação
independente. O terminal mostra a configuração em `stderr` e a resposta do
modelo em `stdout`, que pode ser redirecionada para um arquivo.

A [primeira execução com Gemini](evidencias/primeira-execucao-gemini.md) registra
o caso fictício, os critérios e a resposta observada.

A [comparação do Intermediário](evidencias/intermediario-gemini.md) apresenta
três versões do prompt sobre oito casos e a alternativa de palavras-chave.

A [validação adicional](evidencias/validacao-gemini.md) compara V1 e V3 em
oito mensagens geradas em uma conversa separada.

**Autor** Antonio Sergio Castro de Carvalho Junior.
