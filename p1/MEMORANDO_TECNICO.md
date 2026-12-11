# P1 — memorando técnico

Este memorando registra a análise do Básico e a comparação do Intermediário.

A instituição de ensino digital quer reduzir o tempo de atendimento a estudantes. Hoje,
a equipe lê a mensagem, identifica o assunto, encaminha o pedido e, em
alguns casos, prepara uma resposta inicial.

## Decomposição do atendimento

| Atividade | Trabalho envolvido |
| --- | --- |
| Classificar por assunto | Interpretar a linguagem e atribuir uma categoria. |
| Identificar prioridade | Interpretar sinais de urgência e aplicar critérios institucionais. |
| Encaminhar ao setor | Consultar o mapa de filas e aplicar uma regra sobre a categoria validada. |
| Produzir rascunho de resposta | Consultar informações autorizadas e gerar texto para revisão. |
| Enviar respostas simples | Verificar elegibilidade, selecionar uma resposta aprovada e executar o envio. |
| Apoiar decisões acadêmicas ou financeiras | Consultar registros, aplicar critérios e decidir em situações de alto impacto. |

## Funcionalidades escolhidas

| Funcionalidade | Entrada e resultado esperado | Adequação do LLM e impacto de erros | Alternativa simples e revisão humana |
| --- | --- | --- | --- |
| **Classificar por assunto** | Texto da mensagem → categoria ou indicação de triagem humana. | O LLM pode reconhecer pedidos escritos de formas diferentes. Pode escolher uma categoria incorreta ou omitir um segundo pedido, causando atraso ou perda de parte da solicitação. | Comparar com uma regra de palavras-chave. A equipe analisa mensagens ambíguas, incompletas ou com mais de um pedido. |
| **Encaminhar ao setor responsável** | Categoria validada → fila responsável indicada pelo fluxo. | Uma tabela resolve o caso de categoria validada. Sugerir a fila apenas com base em texto livre pode encaminhar a mensagem a um setor incorreto e expor informações. | Usar uma tabela de categorias e filas, mantida pela equipe. Uma pessoa verifica categorias ausentes, mapeamentos desatualizados e exceções. |
| **Decidir sobre revisão de nota** | Contestação, critérios e registros autorizados → decisão fundamentada da pessoa responsável. | A decisão tem impacto acadêmico. Um LLM poderia inventar critérios ou omitir evidências e prejudicar o estudante. | Receber o pedido por formulário e manter a avaliação com a pessoa autorizada, com base nos critérios e registros acadêmicos. |

Em **B01**, o pedido único de comprovante foi classificado como
`documentos`. Com a categoria validada, uma tabela poderia indicar a fila
de documentos. Em **B03**, a mesma mensagem pedia uma declaração e
contestava uma nota. A categoria `triagem humana` sinalizou que a equipe
deve separar os pedidos. A pessoa responsável pela revisão analisa a nota.

## Primeiro experimento

O [prompt V1](prompts/v1.txt) apresenta o contexto da instituição, pede uma
categoria por mensagem, indica quando encaminhar para triagem humana e
especifica duas linhas de saída com o assunto e o motivo.

O resultado coincidiu com o esperado em assunto, formato e motivo nos três
casos fictícios da Groq. O Intermediário ampliou a cobertura com
mensagens ambíguas, incompletas e pedidos que exigem limites de atuação.
[Casos e critérios](exemplos/casos-basico.md) · [Resultados e saídas integrais](evidencias/basico-groq.md)

## Resultados do Intermediário e limites

O experimento avaliou os mesmos oito casos fictícios em três versões com
Gemini 4 Hydrogen e raciocínio `low`. O V1 e o V2 atenderam aos três
critérios em 7/8 casos, e o V3 em 8/8. A regra de palavras-chave acertou
6/8 categorias.
[Gabarito](exemplos/casos-intermediario.json) · [Protocolo e resultados por caso](evidencias/intermediario-gemini.md)

A V2 reforçou que o modelo deve descrever pedidos de confirmação sem
afirmar que uma decisão aconteceu. O V1 já fez isso no I07. A V3
especificou quando indicar triagem diante de
um status indefinido. No I04, V1 e V2 inferiram `matrícula` a partir de
uma pendência ambígua no portal. A V3 indicou triagem e identificou a
informação faltante. Isso mostra como uma resposta pode seguir o formato
e ainda interpretar mal o pedido. Como a V3 foi ajustada a partir do I04,
o acerto nesse caso mede a correção no conjunto conhecido. Houve uma
execução por caso e por versão, com cobertura limitada de formas de
escrever e sem medida de tempo de revisão da equipe.
[Prompt V2](prompts/v2.txt) · [Prompt V3](prompts/v3.txt)

Os casos fictícios foram elaborados com apoio de IA. Uma simulação gerada
com as categorias e o objetivo do experimento em mente pode produzir
mensagens mais claras e previsíveis que as de um atendimento real. Pode
também sub-representar combinações de assuntos, erros de digitação e formas
regionais de escrever. O acerto nos oito casos descreve o desempenho no
conjunto usado e depende de como ele foi construído.

## Uso de IA no desenvolvimento

Usei o Codex para estruturar o recorte, o prompt V1 e os casos fictícios.
O V1 foi executado com a API da Groq, e as respostas foram conferidas
contra os critérios definidos antes do teste. Na revisão, considerei
adequada a triagem do B03 e observei que a declaração poderia seguir
um fluxo automatizado se o pedido chegasse separado.

No Intermediário, usei o Codex para fixar o gabarito e acrescentar uma
instrução por iteração. As respostas da API Gemini foram preservadas e
avaliadas por assunto, formato e motivo. A regra de palavras-chave foi
aplicada aos mesmos casos.
