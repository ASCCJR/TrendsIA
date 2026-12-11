# TrendsIA — P0: comparador de registros de reunião

Aplicação de terminal para quem precisa conferir suas anotações contra a
transcrição ou registro automático de uma reunião antes de usar as informações.
Compara **valores, quantidades e prazos** e mostra trechos das duas fontes para
conferência humana. Nenhuma fonte é considerada automaticamente correta.

Projeto individual da Capacitação em Agentes de IA — TrendsIA, do Núcleo
Softex Campinas.

## Funcionamento e justificativa

O programa recebe dois textos e faz uma solicitação ao modelo
`openai/gpt-oss-120b`, hospedado na Groq. A resposta é uma tabela textual com
divergências, equivalências, informações presentes em apenas uma fonte e
situações inconclusivas.

O uso de LLM é investigado para associar assuntos escritos de maneiras diferentes
e distinguir propostas de decisões. Conferência manual e busca de números são
alternativas simples; a primeira execução não demonstra superioridade geral.

## Instalação

Ambiente verificado: **Python 3.12.16** e `uv` 0.13.8.
Dependências diretas: `httpx` 0.28.1 (HTTP) e `python-dotenv` 1.2.4 (.env).
As versões resolvidas estão em [requirements.txt](requirements.txt).

Com Python 3.12 e uv já disponíveis, execute na raiz:

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r p0/requirements.txt
```

Alternativa com Python 3.12, venv e pip instalados (ainda não validada nesta etapa):

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r p0/requirements.txt
```

## Configuração

Na raiz do repositório, copie [`.env.example`](../.env.example) para `.env`
se ainda não tiver o arquivo local.

```bash
if [ ! -e .env ] && [ ! -L .env ]; then
  cp .env.example .env
fi
```

Preencha `GROQ_API_KEY` com sua chave. Os demais valores podem ser ajustados
no `.env` ou como variáveis do processo, que têm precedência sobre o arquivo.

| Variável | Padrão se ausente | Para que serve |
| --- | --- | --- |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | Modelo usado pela API. |
| `GROQ_MAX_COMPLETION_TOKENS` | `1800` | Limite de geração, em tokens. Use um inteiro positivo. |
| `GROQ_TIMEOUT_SECONDS` | `45` | Tempo limite de comunicação HTTP, em segundos. Use um número positivo e finito, com ponto para decimais. |

Valores vazios ou inválidos para os limites são rejeitados antes da leitura
dos textos. O `.env` e a `.venv` são ignorados pelo Git. Mantenha a chave
apenas no ambiente local.

Criação e uso da chave: [documentação da Groq](https://console.groq.com/docs/quickstart).
Plano, disponibilidade e [limites](https://console.groq.com/docs/rate-limits)
devem ser conferidos na conta usada por cada pessoa. O script não altera o plano.

## Execução

```bash
.venv/bin/python p0/comparador.py
```

Cole suas anotações e escreva `FIM` numa linha separada. Depois faça o mesmo
com o registro automático. Cada execução válida envia ambos os textos à Groq.

Para executar o exemplo fictício já preparado:

```bash
.venv/bin/python p0/comparador.py < p0/exemplos/entrada.txt
```

Esse exemplo compara R$ 15 mil com R$ 50 mil, 20 participantes com vinte pessoas,
dois prazos diferentes e uma duração presente em apenas uma fonte. A resposta
observada está em [primeira execução](evidencias/primeira-execucao.md).

O diagnóstico vai para `stderr` e contém a duração da comparação quando a
chamada tem sucesso ou uma mensagem de erro em caso de falha. A tabela
continua em `stdout`. Para guardar apenas o diagnóstico localmente:

```bash
.venv/bin/python p0/comparador.py < p0/exemplos/entrada.txt 2> execucao.log
```

## Verificação atual

O exemplo foi executado com a API real da Groq no Básico, no Intermediário
e durante a reprodução do Avançado em uma nova `.venv`. Para repetir, use o
comando do exemplo (consome cota do serviço).

Também foi verificada a sintaxe localmente, sem chamada à API:

```bash
.venv/bin/python -m py_compile p0/comparador.py
```

Os testes locais verificaram o bloqueio de entrada vazia, chave ausente e
modelo em branco. As chamadas reais verificaram a rejeição de uma chave
inválida e de um modelo inexistente. A suíte local verifica também os limites
configuráveis e simula respostas e exceções HTTP. Execute a partir da raiz:

```bash
(cd p0 && ../.venv/bin/python -m unittest discover -s tests -v)
```

Os comandos e resultados estão nos registros do
[Intermediário](evidencias/intermediario.md) e do [Avançado](evidencias/avancado.md).
Esses registros usam os caminhos da tag em que os testes foram feitos.

## Estrutura

- `comparador.py`: `main()` coordena a configuração e leitura dos textos,
  chama `comparar()` e exibe o resultado. A preparação do JSON e a interpretação
  da resposta ficam em funções próprias.
- `requirements.in` / `requirements.txt`: dependências diretas e versões resolvidas.
- [`../.env.example`](../.env.example) com as variáveis do P0 e do P1.
- `exemplos/entrada.txt`: dois registros fictícios terminados por FIM.
- `tests/`: testes locais de configuração, falhas HTTP, validação de respostas e apresentação.
- `evidencias/primeira-execucao.md`: resultado e limites do primeiro teste real.

## Limites conhecidos

- Até 6.000 caracteres somando as duas entradas; somente textos curtos.
- A aplicação usa recursos específicos do GPT-OSS (esforço de raciocínio baixo).
  Trocar apenas o nome do modelo pode exigir ajustes na chamada.
- A saída textual ainda não é validada automaticamente contra as fontes.
  O primeiro resultado incluiu negrito nos trechos e uma linha extra sem dados.
- O modelo pode inventar, omitir ou associar informações incorretamente; conferir
  as fontes antes de agir. Concordância não comprova a veracidade da reunião.
- Sem áudio, integração com reuniões, edição automática de fontes ou envio de ações.
- Os diagnósticos contêm apenas duração ou mensagem de erro. Use material
  fictício ou autorizado para transmissão ao provedor.

## Artefatos da entrega

O [relatório de execução](RELATORIO_EXECUCAO.md) reúne a evolução do
projeto, as decisões e os resultados dos testes.

O vídeo mostra o comparador em execução. [Vídeo de demonstração](https://youtu.be/L7CKQp6Xarw)

As versões de cada marco ficam nas [tags do projeto](https://github.com/ASCCJR/TrendsIA/tags).
