# Evidências do P0 Avançado

## Configuração e diagnóstico

Em 21/11/2026, com Python 3.12.16 e alterações locais a partir de
`p0-intermediario`, a suíte sem acesso à API passou nos dez testes. A
solicitação simulada recebeu o limite padrão de 1.800 tokens e o timeout
de 45 segundos na ausência das variáveis, e recebeu os valores personalizados
de 2.400 e 30,5 segundos quando definidos. Limites inválidos foram recusados
antes da leitura dos textos e da chamada HTTP.
[Testes de configuração](../tests/test_configuracao.py)

```bash
.venv/bin/python -m unittest discover -s tests -v
```

| Cenário | Resultado esperado | Resultado obtido |
| --- | --- | --- |
| Exemplo fictício com a Groq, limite de 2.400 tokens e timeout de 30,5 s | Mostrar as quatro classificações da comparação, registrar a conclusão separadamente e sair com código `0`. | Duas divergências, uma equivalência e uma informação só nas anotações. O único diagnóstico foi `Comparação concluída em 1.35 s.`. Saída `0`. |
| Limite de geração igual a zero | Informar a variável inválida e sair com código `1` antes de pedir os textos. | `GROQ_MAX_COMPLETION_TOKENS deve ser maior que zero.`. Saída `1`. |

As citações ainda receberam marcação em negrito na resposta real, apesar do
pedido de cópia literal. Confira os trechos nas fontes.
[Entrada fictícia](../exemplos/entrada.txt)

Para repetir com os mesmos limites e guardar o diagnóstico localmente:

```bash
GROQ_MAX_COMPLETION_TOKENS=2400 GROQ_TIMEOUT_SECONDS=30.5 \
  .venv/bin/python comparador.py < exemplos/entrada.txt 2> execucao.log
```

## Reprodução em ambiente limpo

Em 21/11/2026, os arquivos públicos da versão executável da branch local
`p0/avancado` foram copiados para uma pasta temporária isolada. A instalação
com uv criou uma nova `.venv`. O `.env` foi preparado a partir do modelo,
com valores padrão e uma chave Groq válida. [Instalação no README](../README.md#instalação)

| Verificação | Resultado observado |
| --- | --- |
| Instalação com `uv` 0.13.8 e Python 3.12.16 | Oito pacotes instalados, incluindo `httpx` 0.28.1 e `python-dotenv` 1.2.4. `uv pip check` confirmou a compatibilidade. |
| Sintaxe e suíte local | A compilação passou e os dez testes passaram sem acesso à Groq. |
| Exemplo fictício com a API real e configuração padrão | Código de saída `0`. A tabela mostrou orçamento e prazo divergentes, participantes compatíveis e duração do treinamento só nas anotações. O diagnóstico foi `Comparação concluída em 1.94 s.`. Algumas citações ainda receberam negrito. |

O uv avisou que precisou copiar os arquivos da dependência ao tentar criar
hard links. A instalação prosseguiu e o `uv pip check` passou. A cópia do
`.env` com `cp -n` funcionou, mas gerou um aviso de portabilidade. O
[README](../README.md#configuração) agora usa uma checagem antes de copiar.
O comando atualizado foi testado separadamente e criou o arquivo a partir
do modelo, preservou um arquivo existente e respeitou um link simbólico.
