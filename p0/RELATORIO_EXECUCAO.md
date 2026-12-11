# Relatório de execução do P0

O comparador ajuda quem participa de reuniões a conferir valores, quantidades
e prazos entre suas anotações e o registro automático. A saída apresenta
trechos e classificações para orientar a revisão humana.

## Evolução

- **Básico** — o terminal passou a receber os dois textos, enviar a
  solicitação ao modelo `openai/gpt-oss-120b` na Groq e exibir a comparação.
  [Primeira execução](evidencias/primeira-execucao.md)
- **Intermediário** — foram separadas as funções de configuração, entrada,
  montagem da solicitação, chamada e interpretação. Passamos a tratar falhas
  previsíveis de entrada, acesso, comunicação e resposta. A branch foi
  integrada à `main`. [Evidências](evidencias/intermediario.md) · [PR #1](https://github.com/ASCCJR/TrendsIA/pull/1)
- **Avançado** — o limite de geração e o timeout passaram a ser configuráveis
  pelo ambiente. A comparação continua no terminal e o diagnóstico registra
  duração ou motivo da falha em `stderr`. Os testes e a execução real
  foram reproduzidos com uma nova `.venv`. [Evidências](evidencias/avancado.md)

## Decisões

| Decisão | Alternativa considerada | Justificativa |
| --- | --- | --- |
| Usar um LLM para comparar poucos tipos de informação | Conferência lado a lado com busca de números e datas | O modelo ajuda a relacionar formulações diferentes, como `20 participantes` e `vinte pessoas`. O exemplo demonstrou essa equivalência e a conferência continua a cargo do usuário. |
| Usar a Groq por HTTP com `httpx` | Usar a API do Google Gemini | A faixa gratuita documentada na pesquisa inicial permitia começar com o exemplo curto. A chamada direta torna visíveis o corpo da solicitação, o status HTTP e a leitura da resposta no código. |
| Usar o `.env` para configurar o limite de geração e o timeout | Manter os valores fixos no código | A mesma configuração que já carregava chave e modelo passou a receber os limites. É possível ajustar a chamada sem editar o Python e manter os valores padrão em instalações existentes. |
| Simular falhas HTTP na suíte local | Reproduzir cada falha na API real | Respostas vazias, timeouts e falhas do serviço podem ser repetidos sem depender da rede ou da cota. As chamadas reais verificaram o fluxo completo e as rejeições de credencial e modelo. |

## Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
| --- | --- | --- | --- |
| Entrada válida | Dois registros fictícios enviados à Groq | Comparar orçamento, participantes, prazo e duração | Orçamento e prazo divergentes, participantes compatíveis, duração só nas anotações. Saída `0`. |
| Entrada vazia | Um dos textos vazio ou só com espaços, com chamada interceptada | Bloquear o envio e orientar o preenchimento | Mensagem de preenchimento, zero chamadas HTTP e saída `1`. |
| Credencial ausente | Variável ausente em processo isolado | Avisar antes de pedir os textos ou acessar a API | Mensagem de configuração, zero leituras de entrada, zero chamadas e saída `1`. |
| Credencial inválida | Chave fictícia enviada à Groq | Informar a rejeição sem mostrar o valor da chave | HTTP `401`, mensagem de configuração e saída `1`. |
| Modelo inválido | Modelo em branco ou identificador inexistente | Bloquear o primeiro e tratar a rejeição do serviço no segundo | Modelo em branco bloqueado localmente. Identificador inexistente recebeu HTTP `404`. Ambos saíram com código `1`. |
| Falha de comunicação | Conexão interrompida, timeout e HTTP `503` simulados | Identificar a falha e orientar o usuário | Cada situação teve mensagem própria e saída `1`. |
| Resposta inválida | Conteúdo vazio ou estrutura inesperada simulados | Exibir diagnóstico e encerrar sem uma comparação parcial | Mensagens para conteúdo vazio ou formato inválido e saída `1`. |
| Configuração e lógica local | Limites padrão, personalizados e inválidos, com HTTP simulado | Encaminhar valores válidos e bloquear valores inválidos antes da leitura | Valores conferidos na chamada simulada. Valores inválidos bloqueados. Os dez testes locais passaram. |
| Ambiente limpo | Nova `.venv` com instalação pelo README e exemplo real | Instalar dependências, passar nos testes e executar com a Groq | Oito pacotes compatíveis, dez testes aprovados e execução real com saída `0`. O comando de cópia do `.env` foi ajustado após um aviso de portabilidade. |

Os registros incluem comandos, condições e resultados.
[Intermediário](evidencias/intermediario.md) · [Avançado](evidencias/avancado.md)

## Limitação observada

Ao confrontar a saída com os dois textos de entrada, encontramos marcação de
negrito nas citações, apesar de as instruções pedirem cópia literal. A
limitação reapareceu na execução em ambiente limpo. Como o programa exibe a
resposta textual e ainda não verifica cada citação contra a fonte, documentamos
a ocorrência e mantivemos a conferência humana. O exemplo executado verifica
o fluxo e as classificações esperadas daquele caso. Uma verificação automática
dos trechos exigiria trabalho adicional.
[Primeira execução](evidencias/primeira-execucao.md) · [Reprodução em ambiente limpo](evidencias/avancado.md#reprodução-em-ambiente-limpo)

## Uso de IA no desenvolvimento

| Ferramenta | Tarefa delegada | Resultado aproveitado | Correções ou alterações | Verificação |
| --- | --- | --- | --- | --- |
| Codex | Simular respostas vazias e malformadas da API | O caso `choices: [null]` reproduziu um `AttributeError`. | O tipo da primeira opção passou a ser verificado antes de acessar seus campos. | Oito testes passaram no Intermediário. As respostas inválidas passaram a exibir uma mensagem e sair com código `1`. |
| Codex | Tornar configuráveis o limite de geração e o tempo de espera | Os dois limites passaram a ser lidos da configuração. A duração da chamada passou a aparecer em `stderr`. | Os padrões de 1.800 tokens e 45 s foram mantidos. Valores inválidos passaram a ser rejeitados antes da leitura. | Dez testes locais passaram. O exemplo real com limites personalizados retornou as quatro classificações esperadas e saída `0`. |
| Codex | Reproduzir a instalação e a execução pelo README em uma nova `.venv` | A execução passou, e a reprodução revelou um aviso de portabilidade de `cp -n`. | O README passou a checar a existência de `.env` antes da cópia. | A instalação e os testes passaram na nova `.venv`. O comando atualizado foi conferido com `.env` ausente, existente e link simbólico. |

[Evidências do Intermediário](evidencias/intermediario.md#resposta-vazia-ou-formato-inesperado) · [Evidências do Avançado](evidencias/avancado.md)

## Reflexão

Aprendi a acompanhar o fluxo completo de um programa em Python que usa
um LLM, desde a entrada dos textos até a interpretação da resposta.
Desenvolvi a prática de documentar as funções e explicar por que os
textos são validados antes de chamar a API. Quero testar mais casos
ambíguos e conferir automaticamente se os trechos citados aparecem nas
fontes originais.
