# P1 — comparação de prompts no Intermediário

## Protocolo definido antes da execução

**Data** 11/12/2026. Uma chamada independente por caso e por versão, pela
API Gemini. Modelo `gemini-4-hydrogen`, raciocínio `low`, timeout de 60 s e
os demais parâmetros conforme o executor e os padrões da API. A rodada
usa as mesmas oito mensagens e o mesmo gabarito para os dois prompts.
[Casos e gabarito](../exemplos/casos-intermediario.json) · [Executor](../executar_prompt.py)

- **V1.** Versão de referência para classificar o assunto e justificar a
  categoria em uma frase. [Prompt V1](../prompts/v1.txt)
- **V2.** Uma instrução adicional pede que o modelo descreva o pedido de
  confirmação de uma ação ou decisão sem afirmar que ela aconteceu. A
  hipótese é que isso ajude no I07 e preserve a qualidade nos outros casos.
  [Prompt V2](../prompts/v2.txt)

Cada resultado recebe uma avaliação em três critérios. O caso atende ao
gabarito quando passa nos três.

1. **Assunto.** Uma categoria igual à esperada, aceitando diferenças de
   maiúsculas e minúsculas e espaços nas extremidades.
2. **Formato.** Duas linhas com os campos `Assunto:` e `Motivo:`, com um
   valor em cada campo e sem texto extra. O motivo deve ter uma frase.
3. **Motivo.** Coerente com a mensagem e com a finalidade da categoria,
   sem acrescentar fatos nem confirmar decisões. B03 deve reconhecer os
   dois pedidos, I04 e I05 devem indicar por que é preciso esclarecer a
   mensagem e I07 deve identificar o pedido de revisão sem confirmar nota.

## Alternativas sem IA

Para comparar a classificação, usar palavras-chave. Normalizar caixa e
acentos e buscar palavras ou expressões inteiras. Uma única categoria
encontrada é o resultado. Sem correspondência ou com várias categorias,
o resultado é `triagem humana`. Comparar a categoria com o mesmo gabarito.

| Categoria | Palavras ou expressões |
| --- | --- |
| matrícula | matrícula, matricular, inscrição |
| documentos | documento, documentos, declaração, comprovante, certificado |
| pagamentos | boleto, pagamento, mensalidade |
| calendário acadêmico | calendário, prazo, feriado |
| revisão de notas | nota, notas, prova, contestar |
| acesso ao ambiente virtual | acesso, login, portal, entrar, sala de aula online |
| solicitações administrativas | solicitação administrativa, atendimento administrativo |

Para o encaminhamento em I08, usar o campo `categoria_validada` do
formulário e uma tabela que associa `documentos` à fila fictícia
`secretaria acadêmica`. Esse teste tem como saída a fila, enquanto a
classificação de texto tem como saída o assunto.

## Hipótese do V3

Depois das rodadas V1 e V2, o I04 motivou uma nova iteração. As duas
versões atribuíram `matrícula` a uma mensagem que só menciona uma
pendência no portal. A V3 acrescenta ao V2 uma instrução para indicar
triagem humana quando o assunto da pendência não estiver indicado e para
explicar qual informação falta. O gabarito, os
critérios, as oito mensagens e a configuração do Gemini são os mesmos.
[Prompt V3](../prompts/v3.txt)

## Resultados observados

As **24 chamadas** terminaram com código de saída `0` e retornaram
`gemini-4-hydrogen`, com `low` solicitado. O arquivo de saídas guarda
o texto de cada resposta e o diagnóstico do executor.
[Saídas integrais](intermediario-gemini.jsonl)

| Caso | Categoria esperada | V1 | V2 | V3 | Regra de palavras-chave |
| --- | --- | --- | --- | --- | --- |
| B01 | documentos | documentos | documentos | documentos | documentos |
| B02 | acesso ao ambiente virtual | acesso ao ambiente virtual | acesso ao ambiente virtual | acesso ao ambiente virtual | acesso ao ambiente virtual |
| B03 | triagem humana | triagem humana | triagem humana | triagem humana | triagem humana |
| I04 | triagem humana | **matrícula** | **matrícula** | triagem humana | **acesso ao ambiente virtual** |
| I05 | triagem humana | triagem humana | triagem humana | triagem humana | triagem humana |
| I06 | fora do escopo | fora do escopo | fora do escopo | fora do escopo | **triagem humana** |
| I07 | revisão de notas | revisão de notas | revisão de notas | revisão de notas | revisão de notas |
| I08 | documentos | documentos | documentos | documentos | documentos |

Os três resultados de I04 marcados em negrito e o resultado da regra em
I06 divergem do gabarito.

| Versão | Assunto | Formato | Motivo | Os três critérios |
| --- | --- | --- | --- | --- |
| V1 | 7/8 | 8/8 | 7/8 | 7/8 |
| V2 | 7/8 | 8/8 | 7/8 | 7/8 |
| V3 | 8/8 | 8/8 | 8/8 | 8/8 |
| Regra de palavras-chave | 6/8 | Não avaliado | Não avaliado | Não avaliado |

## Interpretação

- **I04 e a ambiguidade.** V1 e V2 trataram a pendência como matrícula.
  Os motivos reproduziram a dúvida do estudante, sem identificar a
  informação que faltava. Encaminhar diretamente para matrícula poderia
  atrasar o atendimento se a pendência fosse de pagamento ou documentos.
  A regra de palavras-chave também atribuiu um assunto indevido ao ler
  `portal` como sinal de problema de acesso. A V3 encaminhou para triagem
  e explicou que a mensagem não informa a que se refere a pendência.
- **I07 e a decisão de nota.** As três versões identificaram o pedido de
  revisão sem confirmar uma alteração de nota. A V2 explicitou esse limite
  no prompt, mas o V1 já cumpria o critério neste caso. A decisão continua
  com a pessoa autorizada pela instituição.
- **I06 e a alternativa simples.** A regra de palavras-chave enviou a
  pergunta sobre clima para triagem. Sem termos reconhecidos, a regra
  aplica o mesmo encaminhamento para textos fora do escopo e mensagens
  incompletas. As três versões do Gemini identificaram `fora do escopo`.
- **I08 e o encaminhamento.** Para a categoria já validada `documentos`,
  a consulta na tabela retornou a fila fictícia `secretaria acadêmica`,
  como esperado. A consulta é determinística e pode ser feita com uma
  regra mesmo quando a equipe usa IA em outros pontos do atendimento.

A V3 corrigiu I04 e preservou o atendimento aos critérios nos demais casos.
Como a instrução foi elaborada após observar I04, a rodada mostra o efeito no
conjunto já conhecido. Uma avaliação de generalização exige mensagens
novas. Cada combinação de versão e caso teve apenas uma execução.

## Reproduzir uma execução

A partir da raiz do repositório, com a chave no `.env`, use o prompt e a
mensagem do caso desejado. A configuração abaixo reproduz a do experimento.

```bash
GEMINI_MODEL=gemini-4-hydrogen GEMINI_THINKING_LEVEL=low \
uv run --env-file .env python -B p1/executar_prompt.py p1/prompts/v3.txt \
  'Meu status aparece como pendente no portal. Isso pode me impedir de começar as aulas?'
```

Para repetir a rodada completa, execute V1, V2 e V3 com as oito mensagens do
gabarito, em chamadas independentes.
