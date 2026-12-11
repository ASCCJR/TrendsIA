# P1 — memorando técnico

## Resumo executivo

A instituição de ensino digital quer reduzir o tempo de atendimento a estudantes. Hoje,
a equipe lê a mensagem, identifica o assunto, encaminha o pedido e, em
alguns casos, prepara uma resposta inicial.

O LLM é candidato a **sugerir o assunto para conferência da equipe**. Para
uma categoria já validada, uma **tabela de filas** é suficiente. Revisão
de nota e demais decisões com impacto acadêmico ou financeiro devem
permanecer sob responsabilidade da pessoa autorizada. A recomendação
é adiar o piloto institucional até obter evidência em mensagens novas e
dispor de ambiente, equipe e controles autorizados para a operação.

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
casos fictícios da Groq. O Intermediário ampliou a cobertura com mensagens
ambíguas, incompletas e pedidos que exigem limites de atuação.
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

Na validação adicional, a V1 e a V3 atenderam aos três critérios em 7/8
mensagens inéditas. As duas classificaram o relato de que uma prova
sumiu do sistema como `acesso ao ambiente virtual`. O gabarito previa
triagem humana, pois faltava saber se a mensagem se referia à atividade,
à entrega ou à nota. O ajuste que resolveu o I04 no conjunto inicial
não mostrou o mesmo ganho neste caso. Os oito casos novos foram gerados
com Gemini em uma conversa separada, o que permite testar mensagens que
ficaram fora do ajuste, ainda dentro de uma simulação.
[Validação adicional](evidencias/validacao-gemini.md)

## Aprendizados durante a execução

O estudo começou pela classificação de mensagens em texto livre. No I04,
a pendência vaga levou V1 e V2 a inferirem um assunto que o estudante não
mencionou. No I08, a consulta à tabela funcionou com a categoria já validada.
Ao revisar esses resultados, percebi que o assunto poderia ser coletado
antes do encaminhamento. Se o aluno selecionar `Documentos` e depois
`Declaração` em um formulário guiado, o sistema já recebe o assunto e
pode aplicar a regra da fila. Isso poderia reduzir a necessidade de
interpretar texto livre nas solicitações mais comuns. A consulta à tabela
foi testada no I08. O efeito do formulário completo na triagem ainda
precisaria ser avaliado.
[Evidência do I08](evidencias/intermediario-gemini.md#interpretação)

Essa análise também me levou a pensar nos chamados repetidos. Se o
estudante abre vários chamados sobre um problema que talvez continue pendente,
reaberturas do mesmo protocolo podem sinalizar a recorrência por regra.
Em protocolos distintos com descrições diferentes, a semelhança de texto
é uma hipótese de uso de IA a investigar. Um atendente confirmaria se os
pedidos são sobre o mesmo problema e poderia procurar o estudante para
saber o que ainda falta resolver. A rodada do P1 avaliou a classificação
de mensagens individuais. Detectar recorrências em um histórico seria
um experimento futuro.

## Riscos e controles

| Risco e funcionalidade | Possível impacto | Controle antes de colocar em operação | Responsável humano |
| --- | --- | --- | --- |
| **Assunto errado ou pedido omitido na classificação.** O I04 mostrou uma categoria incorreta. B03 reúne dois pedidos em uma mensagem. | Atraso, envio à fila errada ou perda de parte da solicitação. | Exibir a categoria como sugestão. Exigir confirmação de um atendente antes do encaminhamento. Em pendências sem contexto, pedidos múltiplos e respostas fora do formato, manter o caso na triagem para esclarecer ou separar os pedidos. | A equipe de atendimento confirma ou corrige a classificação e decide o encaminhamento. |
| **Fila errada após a classificação ou o formulário.** O I08 verifica apenas um par de categoria e fila. | Um setor sem atribuição pode ter acesso ao pedido. | Encaminhar com base na categoria validada e numa tabela versionada. Restringir o acesso por fila. Enviar categorias sem mapeamento à triagem. Testar a tabela antes de cada alteração de filas. | A gestão do atendimento revisa a tabela e a equipe de TI configura os acessos. |
| **Exposição de dados no texto ou em anexos.** É um risco de implantação. Os testes usaram mensagens fictícias. | Credenciais, documentos, dados financeiros, notas ou informações de saúde podem chegar a um provedor ou setor sem necessidade. | Extrair localmente só o texto necessário à classificação e remover identificadores, valores de notas e dados de pagamento. Excluir anexos. Encaminhar para tratamento manual se houver conteúdo pessoal que o filtro não consiga avaliar ou retirar com segurança. | A instituição define o que pode ser tratado. TI implementa o filtro e o encarregado orienta e acompanha os controles. |
| **Uso do texto pelo provedor, transferência internacional ou retenção excessiva.** É um risco de implantação do classificador. | Reuso para outra finalidade ou permanência de dados além do necessário, inclusive fora da instituição. | Antes de enviar dados pessoais, documentar finalidade, hipótese legal, destino, subprocessadores, regras de retenção e eventual mecanismo de transferência. Exigir condições contratuais compatíveis com o uso aprovado e verificar como a exclusão será feita. | A instituição, como controladora, aprova o tratamento com apoio do jurídico, do encarregado e de TI. |
| **Acesso indevido aos registros de auditoria.** Aplica-se à classificação e ao encaminhamento. | A cópia de mensagens e respostas pode ampliar a exposição e dificultar a correção de erros. | Registrar protocolo interno, data, versões, categoria sugerida e correção humana. Evitar a cópia integral do texto nos logs. Restringir o acesso por função, auditar consultas e aplicar exclusão automática após o prazo aprovado para a finalidade. | Gestão de atendimento acompanha correções. TI restringe acessos e configura a exclusão. |
| **Desempenho desigual por forma de escrever.** A amostra atual tem cobertura limitada. | Mensagens com erros de digitação, linguagem informal ou outra variante podem receber mais encaminhamentos incorretos ou sofrer atraso. | Testar pares fictícios com o mesmo pedido em formas de escrita diferentes. Medir erros e encaminhamentos à triagem por categoria e tipo de texto. Investigar diferenças e manter revisão humana nos casos afetados. | A supervisão do atendimento revisa as amostras e determina quando suspender o uso de uma categoria. |
| **Confirmação indevida de nota, benefício ou prazo.** O I07 verificou um pedido para confirmar uma nota. Rascunhos e respostas automáticas ainda não foram ensaiados. | Informação falsa apresentada como oficial ou alteração indevida de um registro acadêmico ou financeiro. | Restringir o classificador à categoria e ao motivo, sem acesso de escrita nem permissão de envio. Exigir decisão fundamentada da pessoa autorizada nos casos de impacto. Manter canal de contestação e revisão. | O responsável acadêmico ou financeiro decide e registra os critérios aplicados. A instituição responde a contestações. |
| **Mudança de comportamento ou indisponibilidade do modelo.** O ganho em I04 apareceu em uma iteração e uma execução por caso. | Categorias incorretas após mudanças ou acúmulo de mensagens durante falhas do provedor. | Registrar modelo, versão do prompt e configuração de cada rodada. Reexecutar o gabarito antes de liberar mudanças. Em falhas de serviço ou respostas inválidas, encaminhar para o fluxo manual. | TI controla as versões. A supervisão do atendimento autoriza a liberação ou o retorno ao fluxo manual. |

Para uso institucional, a finalidade proposta do tratamento é ordenar
pedidos por assunto. A instituição deve avaliar a hipótese legal e a
necessidade dos dados para essa finalidade. Notas e dados de pagamento
vinculados a estudantes são dados pessoais. Informações de saúde podem
integrar a categoria de dados pessoais sensíveis. A LGPD prevê minimização,
transparência, segurança e prevenção, além do direito de solicitar
revisão de decisões baseadas exclusivamente em tratamento automatizado
de dados pessoais que afetem interesses. A aprovação humana nas decisões
acadêmicas e financeiras é um controle proposto para este fluxo.
[LGPD, arts. 5º, 6º, 7º, 11, 20 e 46](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)

Se houver transferência internacional de dados pessoais, a instituição
deve verificar o mecanismo aplicável e as salvaguardas antes de autorizar
o envio ao provedor. Apagar identificadores diretos é uma medida de
minimização. Textos livres ainda podem permitir reidentificação pelo contexto.
[ANPD, Regulamento de Transferência Internacional de Dados](https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados)

## Recomendação por funcionalidade

| Funcionalidade | Recomendação | Justificativa |
| --- | --- | --- |
| Classificar mensagens por assunto | **Usar IA com revisão humana**, condicionada à validação para uso institucional. | A V3 superou a regra de palavras-chave no conjunto estudado. O erro do I04 nas versões anteriores mostra por que a categoria precisa de confirmação humana. |
| Identificar prioridade | **Usar solução não baseada em IA.** | Definir critérios explícitos de urgência e encaminhar exceções à equipe. A rodada testou classificação por assunto e não mediu a confiabilidade da priorização automática. |
| Encaminhar ao setor responsável | **Usar solução não baseada em IA.** | A tabela do I08 devolveu a fila esperada a partir de uma categoria validada. A regra pode ser mantida e revisada pela equipe responsável. |
| Produzir rascunho de resposta | **Não implementar nas condições atuais.** | Seria preciso demonstrar acesso controlado a informações atualizadas e medir erros factuais em rascunhos revisados. O experimento concentrou-se em classificar mensagens. |
| Enviar respostas automaticamente | **Não implementar nas condições atuais.** | Antes de autorizar um envio, seria preciso validar a elegibilidade do caso e a correção da resposta, inclusive em mensagens com pedidos combinados como B03. |
| Apoiar decisão acadêmica ou financeira | **Usar solução não baseada em IA.** | Receber a solicitação por formulário e manter a decisão fundamentada com o responsável. O I07 demonstra o limite da classificação ao identificar um pedido de revisão de nota. Benefícios e sanções exigem seus procedimentos institucionais próprios. |

## Decisão sobre piloto

Uma avaliação em pequena escala pode começar em ambiente simulado com
mensagens fictícias. O sistema sugere a categoria, e a avaliação confere
a sugestão e o tempo de revisão. Num piloto operacional, a equipe de
atendimento validaria cada sugestão antes de encaminhar uma solicitação
e compararia o resultado com o processo habitual.

Recomenda-se **adiar o piloto institucional**. A V3 acertou oito casos
fictícios já conhecidos durante o desenvolvimento e sete de oito numa
rodada inédita da mesma simulação. A divergência em uma mensagem ambígua
reforça a necessidade de testar outras formas de escrever, além de medir
se a conferência humana economiza tempo em comparação com o fluxo atual.
Os controles de dados e as condições do provedor também precisam de
verificação institucional.

**Estrutura disponível.** O P1 prevê análise e experimentação com prompts
e casos fictícios. O enunciado não prevê que o programa disponibilize uma
instituição parceira, um ambiente de atendimento autorizado, uma equipe
designada para supervisionar a operação ou acesso a mensagens reais. Essa
estrutura é condição para um piloto operacional no atendimento.
[Escopo e limites do P1 no Moodle](https://ead.hardware.org.br/course/section.php?id=2133)

Para reconsiderar um piloto apenas de sugestão de assunto, a equipe
de atendimento deve avaliar casos fictícios inéditos, escritos ou
revisados por pessoas e reservados até a configuração do prompt estar
fechada. Definir o gabarito antes das chamadas e atribuir a correção a
uma pessoa com critérios independentes do modelo avaliado. Essas medidas
reduzem a chance de a simulação favorecer o próprio classificador.
Comparar com o processo convencional pelo acerto por categoria, pelos
pedidos perdidos, pelos encaminhamentos errados e pelo tempo de revisão.
O teste deve incluir ambiguidades, múltiplos pedidos e
solicitações de decisões. Um erro que exponha dados a uma fila indevida
ou confirme uma decisão inexistente impede avançar sem investigação e
correção. Antes de usar mensagens reais, a instituição precisará autorizar
o tratamento, o acesso e a retenção e testar o retorno ao fluxo manual.

## Evolução por nível

- **Básico.** Decompôs-se o atendimento e testou-se o V1 em três casos.
- **Intermediário.** Compararam-se três versões em oito casos, uma regra
  de palavras-chave e uma tabela de encaminhamento.
- **Avançado.** A análise ligou erros e riscos a controles e responsáveis,
  sustentando as recomendações por funcionalidade e a decisão sobre piloto.

## Uso de IA no desenvolvimento

Usei o Codex para estruturar o recorte, o prompt V1 e os casos fictícios.
O V1 foi executado com a API da Groq, e as respostas foram conferidas
contra os critérios definidos antes do teste. Na revisão, considerei
adequada a triagem do B03 e observei que a declaração poderia seguir
um fluxo automatizado se o pedido chegasse separado.

No Intermediário, usei o Codex para fixar o gabarito e acrescentar uma
instrução por iteração. As respostas da API Gemini foram preservadas e
avaliadas por assunto, formato e motivo. A regra de palavras-chave foi
aplicada aos mesmos casos. No Avançado, usei o Codex para estruturar a
matriz de riscos a partir dos casos e das referências oficiais de proteção
de dados.

Na validação adicional, usei o Gemini no navegador para gerar um novo
conjunto de mensagens fictícias e um gabarito. As categorias esperadas
foram registradas antes das chamadas e comparadas com as saídas da API.
[Casos e protocolo da validação](evidencias/validacao-gemini.md)

## Reflexão final

O P1 reforçou para mim a importância da engenharia de prompt. No I04,
vi como uma instrução mais precisa ajudou o modelo a reconhecer uma
pendência ambígua e encaminhá-la para triagem humana.

Também percebi a importância de olhar para o projeto do ponto de vista
técnico e de negócio. Acredito que observar o fluxo de atendimento me
ajudou a pensar no formulário guiado. A maneira como o pedido chega à
instituição pode simplificar a triagem antes mesmo de escolher a tecnologia.

Minha maior dificuldade foi decidir até onde os resultados sustentavam
a recomendação. A V3 acertou os oito casos iniciais, mas um deles tinha
motivado o próprio ajuste. Na rodada com mensagens novas, V1 e V3 ficaram
em 7 de 8 e divergiram do gabarito no mesmo caso ambíguo.

Para avaliar além dos casos usados no ajuste, pedi oito mensagens
fictícias em uma nova conversa no navegador com Gemini 4 Hydrogen em
`low`. A comparação usou o mesmo modelo e o mesmo nível de raciocínio
pela API. Gerar os exemplos em um contexto separado reduziu o risco de
preparar novos casos a partir dos erros já conhecidos. A amostra ainda
reflete exemplos produzidos pelo Gemini.

Nos próximos projetos, quero testar casos inéditos com o gabarito
definido antes da execução. Também quero estudar como a escolha do modelo
e da forma de acesso, como navegador, API ou aplicativo, pode influenciar
as respostas e a reprodução dos testes. Nas comparações, pretendo
registrar essas condições e variar um fator de cada vez conforme o
objetivo de cada projeto.
