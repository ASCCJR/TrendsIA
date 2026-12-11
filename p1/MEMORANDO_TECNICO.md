# P1 — memorando técnico

Este memorando registra a análise inicial do nível Básico.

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
casos fictícios da Groq. A próxima etapa vai ampliar a cobertura com
mensagens ambíguas, incompletas e pedidos que exigem limites de atuação.
[Casos e critérios](exemplos/casos-basico.md) · [Resultados e saídas integrais](evidencias/basico-groq.md)

## Uso de IA nesta etapa

Usei o Codex para estruturar o recorte, o prompt V1 e os casos fictícios.
O V1 foi executado com a API da Groq, e as respostas foram conferidas
contra os critérios definidos antes do teste. Na revisão, considerei
adequada a triagem do B03 e observei que a declaração poderia seguir
um fluxo automatizado se o pedido chegasse separado.
