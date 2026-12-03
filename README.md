<!-- fullWidth: true tocVisible: false tableWrap: true -->
# Corretor de Frases (Português e Inglês) com LLM

programa de terminal que recebe uma frase em português ou inglês e a envia a uma LLM (via Ollama)

para corrigir a Ortografia, gramática e pontuação, sem mudar o sentido da frase.

## Requisitos

- python 3.13.5
- Ollama instalado e rodando, comum modelo baixado ( por exemplo, 'ollama pull llama3.2 )

## Instalação

```bash
python -m venv .venv
```

```bash
source .venv/Scripts/activate.bat  #Git Bash;
#no PowerShell: .venv\Scripts\Activate.ps1
#no VsCode: .venv\Scripts\activate.bat
```

```bash
pip install -r requirements.txt # para instalar o ollama direto do terminal
```

## Configuração

O programa lê duas variáveis de ambiente. Ambas são opcionais.

| Variável           | Para que serve                                                                          | Padrão                   |
| ------------------ | --------------------------------------------------------------------------------------- | ------------------------ |
| OLLAMA_HOST        | Endereço do servidor Ollama                                                             | "http://localhost:11434" |
| OLLAMA_MODEL       | Modelo usado                                                                            | "llama3.2                |
| OLLAMA_TEMPERATURE | Temperatura do modelo, de 0 a 2, se temperatura = 0 as respostas seram mais previsíveis | "0"                      |
| OLLAMA_MAX_TOKENS  | Limite de tokens da resposta (inteiro maior que zero na declaração)                     | "1024"                   |
| LOG_LEVEL          | Nível dos logs: DEBUG, INFO, WARNING ou ERROR                                           | "INFO"                   |
| LOG_FILE           | Arquivo onde os logs são gravados                                                       | "logs/corretor.log"      |

## Execução

```bash
python main.py
```

## Exemplo

Digite uma frase: hello how are you

Retorno: Hello, how are you?

O que mudou: Pontuação

### Limitações conhecidas

- Modelos pequenos podem inventar explicações ou ignorar o formato pedido.

## Versões testadas

- Python 3.13.5

| Biblioteca    | Versão | Para que serve                                             |
| ------------- | ------ | ---------------------------------------------------------- |
| ollama        | 0.6.3  | Cliente do servidor Ollama                                 |
| python-dotenv | 1.2.4  | Leitura do arquivo '.env'                                  |
| httpx         | 0.28.1 | Erros de rede, tempo esgotado (e também usado pelo ollama) |
| pytest        | 9.2.0  | Testes (só desenvolvimento)                                |

Modelo usado nos testes reais: 'lamma3.2' (Ollama local).

## Logs

O programa grava registros simples em "logs/corretor.log": 

- Início da execução ( modelo, tempo limite, se há credencial configurada),
- Idioma e tamanho da frase,
- Duração do tipo de erro.
- Os logs "\`nunca´" guardam as frases digitadas, a resposta do modelo, a chave de acesso nem o endereço do servidor.
- A pasta "logs/" fica fora do GitHub.