<!-- fullWidth: true tocVisible: true tableWrap: true -->
# Corretor de Frases (Português('br')e Inglês) com LLM

programa de terminal que recebe uma frase em português ou inglês e a envia a uma LLM (via Ollama)

para corrigir a Ortografia, gramática e pontuação, sem mudar o sentido da frase, e explica o que mudou na frase de forma simples.

## Problema e público

- Problema: Quem estuda um idioma as vezes costuma escrever frases com erros enão sabe o que errou e nem o por quê errou no contexto.

  Corretores comuns marcam o erro, mas raramente explicam o por que da correção.
- Público: Estudantes de português e de inglês que querem fazer correções em frases curtas e entender as correções que devem ser feitas.

## Por que usar uma LLM

Regras fixas de gramática cobrem poucos casos e não explicam o motivo da correção em linguagem natural. Uma LLM aceita frases livres, corrige em dois

idiomas com o mesmo programa e devolve uma explicação em português(br).

Em contrapartida, ela pode errar ou inventar explicações. Por isso o programa valica o formato da resposta e as limitações estão documentadas abaixo.

### Como funiciona

- O usuário informa o idioma da frase(pt-(português) ou en-(inglês)) e digita a frase.
- O prograa valida a entrada (não pode ser vazia nem passar de 500 caracteres).
- A frase é enviada á LLM entre marcas <frase>…</frase>, junto com uma instrução que manda corrigir sem traduzir e sem responder ao conteúdo da frase.
- A resposta é tratada: remove Markdown e blocos <think>, confere se não está vazia e separa " Frase corrigida " de " O que mudou ".
- O resultado é exibido, se algo falhar, o programa mostra uma mensagem clara e encerra.

## Estrutura do código:

| corretor/   | explicão abreviada                                 |
| ----------- | -------------------------------------------------- |
| config.py   | Carregamento e validação da configuração           |
| prompt.py   | Validação da frase e montagem da solicitação       |
| llm.py      | chamada ao modelo e tradução dos erros do servidor |
| resposta.py | tratamento da resposta                             |
| servico.py  | fluxo completo (validar, chamar, tratar) e logs    |
| cli.py      | entrada e saída no terminal                        |
| logs.py     | registros de execução                              |
| erros.py    | erros esperados, com mensagens compreensíveis      |
| tests/      | testes com integração simulada                     |
| main.py     | porta de entrada                                   |

## Limites do projeto

- Trabalha com frases curtas (até 500 caracteres), uma por execução.
- Só português do Brasil e inglês.
- Não guarda histórico e não tem interface web.
- Não substitui a revisão de uma pessoa.

## Requisitos

- python 3.13.5
- Ollama instalado e rodando, comum modelo baixado ( por exemplo, ollama pull llama3.2 )

## Instalação

```bash
git clone https://github.com/Marcos-Roberto-Souza/p0-corretor-de-frases.git
cd p0-corretor-de-frases
python -m venv .venv
```

```bash
source .venv/Scripts/activate.bat  #Git Bash;
#no PowerShell: .venv\Scripts\Activate.ps1
#no VsCode: .venv\Scripts\activate.bat
```

```bash
python.exe -m pip install --upgrade pip # atualizar o pip antes no ambiente local
pip install -r requirements.txt # para instalar o ollama direto do terminal
cp .env.example .env # no CMD: copy .env.example .env
```

## Configuração

O programa lê duas variáveis de ambiente. Ambas são opcionais.

| Variável           | Para que serve                                                                          | Padrão                           |
| ------------------ | --------------------------------------------------------------------------------------- | -------------------------------- |
| OLLAMA_HOST        | Endereço do servidor Ollama                                                             | "http://localhost:11434"         |
| OLLAMA_MODEL       | Modelo usado                                                                            | "llama3.2                        |
| OLLAMA_TIMEOUT     | Tempo limite de cada chamada, em segundos                                               | 60                               |
| OLLAMA_VERIFY_SSL  | Verificar o certificado SSL do servidor                                                 | true                             |
| OLLAMA_API_KEY     | Credencial, só se o servidor exigir autenticação                                        | vazio (no momento sem chave api) |
| OLLAMA_TEMPERATURE | Temperatura do modelo, de 0 a 2, se temperatura = 0 as respostas seram mais previsíveis | "0"                              |
| OLLAMA_MAX_TOKENS  | Limite de tokens da resposta (inteiro maior que zero na declaração)                     | "1024"                           |
| LOG_LEVEL          | Nível dos logs: DEBUG, INFO, WARNING ou ERROR                                           | "INFO"                           |
| LOG_FILE           | Arquivo onde os logs são gravados                                                       | "logs/corretor.log"              |

#### Observações sobre o acesso á LLM :

- O ollama local não exige autenticação, então OLLAMA_API_KEY fica vazia, Se o servidor exigir a chave e você não ter,

  o programa informa isso sem mostrar a chave.
- Para um servidor com certificado autoassinado, use OLLAMA_VERIFY_SSL=false, que o padrão é verificar.
- O arquivo .env fica fora do Github. Nunca coloque dados reais no .env.example

## Execução

```bash
python main.py
```

## Exemplos de entrada e saída

terminal usuário - Digite uma frase: hello how are you

LLM - Retorno: Hello, how are you?

LLM - O que mudou: Pontuação

#### Entrada inválida (fraze vazia):

terminal usuário - Idioma da frase (pt = português, en = inglês): pt

terminal usuário - Digite uma frase para corrigir:

Saída - Erro: Digite uma frase antes de enviar.

## Mensagens de erro

O programa encerra com uma mensagem compreensível, sem traceback ( sem retorno a entrada).

| Situação                             | O que o usuário vê                                                                               |
| ------------------------------------ | ------------------------------------------------------------------------------------------------ |
| Frase vazia                          | Digite uma frase antes de enviar.                                                                |
| Frase longa demais                   | A frase é longa demais (máximo de 500 caracteres).                                               |
| Idioma inválido                      | Opção inválida. Digite 'pt' ou 'en'. (o programa volta a pergunta novamente nesse trecho).       |
| OLLAMA_HOST sem http:// ou https://  | A variável OLLAMA_HOST deve começar com http:// ou https://.                                     |
| Credencial exigida e não configurada | O servidor exige credencial e nenhuma foi configurada. Defina a variável OLLAMA_API_KEY.         |
| Credencial recusada                  | O servidor recusou  a credencial. Confira o valor de OLLAMA_API_KEY.                             |
| Modelo inexistente                   | O modelo '…' não foi encontrado no servidor. Confira a variável OLLAMA_MODEL.                    |
| Servidor indisponível (502/503/504)  | O servidor da LLM está indisponível ou sobrecarregado. Tente de novo em alguns minutos.          |
| Tempo esgotado                       | O servidor não respondeu em N segundos. Tente de novo ou aumente OLLAMA_TIMEOUT.                 |
| Falha de conexão                     | Não foi possível conectar ao servidor. Confira OLLAMA_HOST, a rede e se o servidor está rodando. |
| Resposta vazia ou fora do formato    | A resposta do modelo veio fora do formato esperado. Tente novamente.                             |
| Erro não previsto                    | Erro inesperado (TipoDoErro). Consulte o arquivo de logs.                                        |

## Testes reais e simulados

| Cenário                                                                       | Tipo     | Onde                                        |
| ----------------------------------------------------------------------------- | -------- | ------------------------------------------- |
| Correção de frases com o modelo local                                         | Real     | python main.py (Ollama local, llama3.2)     |
| Frase vazia                                                                   | Real     | python main.py                              |
| Ollama fechado                                                                | Real     | python main.py com o Ollama encerrado       |
| Modelo inexistente, OLLAMA_HOST sem protocolo, timeout (OLLAMA_TIMEOUT=0.001) | Real     | python main.py com a variável definida      |
| Credencial ausente e inválida (401/403)                                       | Simulado | tests/test_llm.py                           |
| Servidor indisponível, timeout, falha de conexão,outros códigos               | Simulado | tests/test_llm.py                           |
| Resposta vazia, sem rótulo, com Markdown, formato inexperado                  | Simulado | tests/test_resposta.py                      |
| Entrada vazia, longa demais, idioma inválido                                  | Simulado | tests/test_prompt.py, tests/test_servico.py |
| Configuração padrão e valores inválidos                                       | Simulado | tests/test_config.py                        |
| Logs sem frase, resposta, chave, nem endereço                                 | Simulado | tests/test_logs.py                          |
| Códigos de saída e erro inesperado no terminal                                | Simulado | tests/test_cli.py                           |

O Ollama local não exige autenticação, Por isso a credencial ausente e a inválida são mostradas com um cliente falso, e a chamada real á LLM

demonstra o funcionamento normal.

## Executando os testes

#### Os testes não usam rede nem a LLM real.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Resultado esperado:  64 passed

## Logs

O programa grava registros simples em "logs/corretor.log":

- Início da execução ( modelo, tempo limite, se há credencial configurada),
- Idioma e tamanho da frase,
- Duração do tipo de erro.
- Os logs "\`nunca´" guardam as frases digitadas, a resposta do modelo, a chave de acesso nem o endereço do servidor.
- A pasta "logs/" fica fora do GitHub.

### Limitações conhecidas

- Modelos pequenos podem inventar explicações ou descrever mal uma correção, a frase a ser corrigida costuma estar certa em casos simples,

  mas a explicaçã em "O que mudou" pode trocar pontuações ou citar mudanças que não ocorreram.
- Mesmo com a instrução proibindo, o modelo pode traduzir frases curtas ou quebradas ( por exemplo, about how pizza foi traduzida para o português)

  e acrescentou palavras na frase.
- Já houve casos em que a LLM respondeu á frase como se fosse uma pergunta direcionada para ele. Esso foi reduzido com as marcas <frase> e em

  um exemplo no prompt, mas pode ocorrer vários outro erros não testados no modelo.
- A mesma frase pode gerar explicações diferentes em execuções distintas.
- Tempo de resposta: em um teste com o Ollama local, a primeira frase a chamada demorou cerca de 37 segundos, e a segunda cerca de 10 segundos.

  O tempo limite configurado padrão é de 60 segundos e pode ser ajustado com a variável OLLAMA_TIMEOUT.
- A qualidade depende do modelo usado.

## Versões testadas

- Python 3.13.5

| Biblioteca    | Versão | Para que serve                                             |
| ------------- | ------ | ---------------------------------------------------------- |
| ollama        | 0.6.3  | Cliente do servidor Ollama                                 |
| python-dotenv | 1.2.4  | Leitura do arquivo '.env'                                  |
| httpx         | 0.28.1 | Erros de rede, tempo esgotado (e também usado pelo ollama) |
| pytest        | 9.2.0  | Testes (só desenvolvimento)                                |

Modelo usado nos testes reais: 'lamma3.2' (Ollama local).

### Vídeo da execução

Link: ( " https:// "  Para adicionar quando estiver pronto ).