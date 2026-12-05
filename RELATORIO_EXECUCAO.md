<!-- fullWidth: false tocVisible: false tableWrap: true -->
# Relatório de Execução do Corretor de Frases (PT/EN) com LLM

## Evolução por nível

- ### Básico (p0-basico):

  O programa de terminal em Python que lê uma frase de entrada com input( ), envia ao Ollama (modelo usado llama3.2) e mostra a resposta. Endereço e modelo vêm de variáveis de ambiente, com requirements.txt e .gitignore.
- ### Intermediário (p0-intermediario):

  O código foi separado em módulos como pedido no enunciado (config, prompt, llm, resposta, servico, cli, erros). Fazendo alguns tratamentos de erros o código passou a impedir entrada vazia, perguntar o idioma e tratar configurações inválidas, credencial ausente e inválida, servidor indisponível, falha de comunicação, timeout e reposta vazia ou fora do formato, sempre com mensagens compreensível para o usuário. Adicionando  o .env.Example e README e testado a integração com o pytest e passou 45 testes simulados. A branch feature/tratamento-de-erros foi integrada pelo pull request #1.
- ### Avançado (p0-avancado):

  Adicionado ao código a Temperatura e o limite de tokens configuráveis pelo .env, logs em arquivo sem a frase, a resposta, a chave nem o endereço o servidor, versões das bibliotecas fixadas, feito o teste de validação e passou 64 passed, e também feito a validação em ambiente limpo para verificação do README, se um usuário qualquer conseguiria rodar em seu ambiente novo, e foi feito o teste e validação e também passou, então concluiu - se que o repositório já está pronto para ser entregue e avaliado.

## Decisões principais

| Decisão                                                                       | Alternativa considerada                                       | Justificativa                                                                                                                           |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| separar o núcleo(config, prompt, chamada, resposta) das telas                 | Manter tudo em um único main.py, como Básico                  | Cada responsabilidade fica isolada e testável sem rede. O mesmo núcleo pode servir a outra interface                                    |
| Enviar a frase entre marcas <frase>…</frase> e incluir exemplos no prompt     | Só regras escritas na instrução                               | O modelo respondeu how old you are como se fosse uma pergunta a ele. As marcas e o exemplo com pergunta fez com que o modelo corrigi-se |
| Não fixar o seed no modelo                                                    | seed=42, para resposta repetíveis                             | Como seed=42 o modelo traduziu hello how are you e repetia sempre esse erro: repetível, mais começou a piorar                           |
| Separar a resposta pelo rótulo → O que mudou:                                 | Exigir → Frase corrigida: e recusar respostas sem esse rótulo | O modelo pequeno esquecia o primeiro rótulo. O programa normaliza a saída em vez de falhar.                                             |
| Nunca registrar a frase, a resposta, a chave nem o endereço endereço nos logs | Registrar a frase para facilitar o diagnóstico                | Evita guardar dados do usuário e dados de acesso. O log traz só idioma, tamanho, duração e tipo de erro.                                |

## Testes e Resultados

| Entrada ou situação                                                                                        | Resultado esperado                 | Resultado obtido                                                                             | Teste           |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------- | -------------------------------------------------------------------------------------------- | --------------- |
| hello how are you (en)                                                                                     | Hello, how are you?                | Correto, com a explicação Pontuação.                                                         | Sucesso         |
| how old you are (en)                                                                                       | How old are you?                   | Frase correta, explicação imprecisa (disse que ou virou are, mas a ordem das palavras mudou) | Sucesso         |
| acho que eu não sei nadar (pt), no clone limpo                                                             | Acho que eu não sei nadar.         | Frase correta, explicação errada (citou "acento em "acho", que não existe).                  | Sucesso         |
| about how pizza (en)                                                                                       | Frase corrigida em inglês          | Traduziu para sobre como a pizza.                                                            | Falha do modelo |
| oi tudo você bem com (pt)                                                                                  | Correção sem palavras novas        | Acrecentou "você"                                                                            | Falha do modelo |
| Frase vazia                                                                                                | Mensagem de erro e encerramento    | Digite uma frase antes de enviar                                                             | Falha tratada   |
| Idioma digitado (fr)                                                                                       | Pedir de novo                      | Opção inválida. Digite 'pt' ou 'en'. e pergunta novamente                                    | Falha tratada   |
| Ollama fechado                                                                                             | Mensagem de falha de conexão       | Não foi possível conectar ao servidor….                                                      | Falha tratada   |
| OLLAMA_MODEL inexistente                                                                                   | Mensagem de modelo não encontrado  | O modelo '….' não foi encontrado no servidor…                                                | Falha tratada   |
| OLLAMA_HOST=localhost:11434                                                                                | Mensagem de configuração inválida  | A variável OLLAMA_HOST deve começar com http:// ou https://.                                 | Falha tratada   |
| OLLMA_TIMEOUT=0.001                                                                                        | Mensagem de tempo esgotado         | O servidor não respondeu em 0.001 segundos…                                                  | Falha tratada   |
| Credencial ausente e inválida (401/403), servidor indisponível, timeout, resposta vazia ou fora do formato | Erro específico, sem vazar a chave | Cobertos por 64 testes com cliente falso, todos aprovados                                    | Simulado        |
| Novo clone, novo .venv, seguindo o README.md                                                               | Programa e testes funcionando      | python main.py e python -m pytest -q , funcionaram (64 passed)                               | Ambiente limpo  |

Os testes reais usaram o Ollama local com llama3.2. A credencial ausente e a inválida só foram demonstrada por testes simulados, porque o Ollama local não exige autenticação.

## Falhas e limitações

1. O modelo respondeu á frase em vez de corrigi-la.
   - O que aconteceu: digitei → how old you are  e recebi uma resposta em português sobre a idade do modelo.
   - Como foi identificado: O programa recusou a resposta por estar fora do formato, um print temporário mostrou o texto inteiro.
   - Como foi tratado o erro: marcas <frase>, a regra "nunca responda ao conteúdo da frase" e um exemplo com pergunta no prompt.
   - Situação: Resolvido no caso testado, mas pode ocorrer o mesmo erro ou outros erros, em outros modelos.
   1. Nomes de arquivo com minúsculas não chegaram ao GitHub
      - O que aconteceu: Quando foi feito a clonagem do projeto e rodando o pyhton main.py, deu ModuleNotFoundError (corretor.cli, depois corretor.llm).
      - Como foi identificado: na validação do ambiente no clone, mas nas pasta local original rodava sem problemas
      - Como foi tratado: core.ignorecase desligado e renomeação com git mv em dois passos .
      - Depois de seguir os passos do README.md de instalação e clonar o repositório ao rodar o comando de execução -->  python main.py, foi obtido um erro nos nomes dos arquivos ,

        Teste executado:

        (.venv) F:\\meus-estudos-desenvolvimento\\p0-corretor-de-frases>python main.py

        Traceback (most recent call last):

        File "F:\\meus-estudos-desenvolvimento\\p0-corretor-de-frases\\main.py", line 5, in <module>

        ```
        from corretor.cli import main
```

        ModuleNotFoundError: No module named 'corretor.cli'

        O protótipo está rodando localmente e quando foi para o repositório foi com os nomes antigos, terá que ser feito a correção e renomear os arquivos 1 a 1 no sistema e fazer um push correto para o repositório para que outros usuários possa seguir os passos e conseguir rodar o protótipo em seu ambiente local.

        Comandos ultilizados para Fazer a correção no git remoto

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git config core.ignorecase false

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git ls-files | grep -E "\[A-Z\]"

        .env.Example

        README.md

        corretor/Cli.py

        corretor/Llm.py

        corretor/Resposta.py

        corretor/Servico.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/Cli.py corretor/tmp_cli.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/tmp_cli.py corretor/cli.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/lli.py corretor/tmp_lli.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/tmp_lli.py corretor/llm.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/Resposta.py corretor/tmp_Resposta.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/tmp_Resposta.py corretor/resposta.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/Servico.py corretor/tmp_Servico.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git mv corretor/tmp_Servico.py corretor/servico.py

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git ls-files | grep -E "\[A-Z\]"

        .env.Example

        README.md

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git status

        On branch feature/avancado

        Your branch is up to date with 'origin/feature/avancado'.

        Changes to be committed:

        (use "git restore --staged <file>..." to unstage)

        ```
            renamed:    corretor/Cli.py -> corretor/cli.py
        
            renamed:    corretor/Llm.py -> corretor/lli.py
        
            renamed:    corretor/Resposta.py -> corretor/resposta.py
        
            renamed:    corretor/Servico.py -> corretor/servico.py
```

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git commit -m "correção dos nomes dos arquivos registrados no Git devido ter subido com primeira maiúscula e substituidos por todos os principais com minúsculas no git"

        \[feature/avancado 76bc0d5\] correção dos nomes dos arquivos registrados no Git devido ter subido com

        primeira maiúscula e substituidos por todos os principais com minúsculas no git

        4 files changed, 0 insertions(+), 0 deletions(-)

        rename corretor/{Cli.py => cli.py} (100%)

        rename corretor/{Llm.py => lli.py} (100%)

        rename corretor/{Resposta.py => resposta.py} (100%)

        rename corretor/{Servico.py => servico.py} (100%)

        AzureAD+MARCOSROBERTORODRIGU@DESKTOP-U0NS141 UCRT64 /f/P0-Projetos (feature/avancado)

        $ git push

        Enumerating objects: 5, done.

        Counting objects: 100% (5/5), done.

        Delta compression using up to 8 threads

        Compressing objects: 100% (3/3), done.

        Writing objects: 100% (3/3), 465 bytes | 465.00 KiB/s, done.

        Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)

        remote: Resolving deltas: 100% (2/2), completed with 2 local objects.

        To https://github.com/Marcos-Roberto-Souza/p0-corretor-de-frases.git
      - Situação: Renomeado todos os arquivos e erro corrigido.

                
   2. Erros de digitação nos módulos e nos testes. 
      - Nomes indefinidos (resposta, parte, \_erro_para_status), uma classe com acento, 

        um raise logger.info(…) e um formato de log com message.
      - Foram identificados pelos tracebacks e pelo pytest, e corrigidos uma a um.
      - Os testes evitaram que alguns chegassem ao uso real.
   3.  Limitação permanente no modelo pequeno.
      - O llama3.2 pode traduzir, acrescentar palavras e dar explicações imprecisas ou inventadas,

        e a mesma frase pode receber explicações diferentes.
      - Permanece porque é um limite do modelo, e o programa valida o formato da resposta, mas não o conteúdo.
      - A primeira chada do modelo leva cerca de 37 a 40 segundos parar responder e a segunda de 10 a 15 segundos, caso o tempo limite do modelo usado demorar pode ajustar o tempo limite maior que 60 segundos que foi o que foi configurado para esse modelo.

## Uso de IA no desenvolvimento

#### Ferramenta: Claude (chat). Eu digitei, executei e testei o código sugerido.

| Tarefa delegada                                       | Resultado aproveitado                                          | Correções ou alterações realizadas                                 | Verificação                                      |
| ----------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------ |
| Estrutura em módulos e primeira versão do código      | Divisão em config, prompt, llm, resposta, servico, cli e erros | Corrigi erros de digitação e de indentação ao transcrever o código | Tracebacks, pytest e execução real               |
| Testes simulados com cliente falso                    | Os cenários de credencial, timeout e resposta inválida         | Corrigi os nomes de arquivos e de variáveis nos testes             | python -m pytest -q (64 passed)                  |
| Ajuste do prompt                                      | Marcas <frase>…</frase> e exemplos                             | Removi o seed=42 sugerido, que piorava as respostas esperadas      | Testes reais com várias frases                   |
| Parâmetros do modelo e logs                           | Variáveis .env, formato dos logs                               | Corrigi textos de mensagens e do formato do log                    | Testes automatizados e leitura do arquivo de log |
| README e diagnósticos de erros (Git, pytest, Windows) | Estrutura do README e os passos de correção                    | Reescrevi  trechos e adaptei comandos ao meu terminal              | Validação em ambiente limpo                      |

## Reflexão final

##### (escrita com minhas palavras)

## Principal aprendizado

Ao longo do projeto estava perdido e nem sabia como começar, como estruturar e como fazer para resolver o problema proposto, aprendi que não é bom fazer muitas coisas ao mesmo tempo e sim fazer parte por parte, dividir as tarefas em pequenas fatias, fazendo passo a passo e ao final ter várias idéias em que possa implementar, apesar de estar fazendo com a IA, aprendi que nem sempre tudo que vai em informar é o certo e que devo sempre testar e executar antes de qualquer decisão, e depois de ter testado e ajustado ai sim chegou a hora de executar o código com ajustes feitos e testados varias e varias vezes.

Aprendi também a documentar meu código por que estava perdido e não sabia como documentar o código e o que fazer não vou dizer que fiquei um expert, mas agora sei como documentar o básico do meu código, e sei que a documentação é um passo a passo de como ó código pode ser instalado e executado no ambiente,

um guia para o desenvolvedor.

## Competência mais desenvolvida

Em cada codificação feita foi aprimorado o conhecimento da linguagem Python e que não é só digitar um input() e adicionar em uma lista, mas sim seguir uma ordem e uma série de passos para chegar no objetivo final, desenvolvi um pouco mais de conhecimento da linguagem e como declarar minhas funções e tratamentos de erros, coisa simples que as vezes a gente erra muito e não sabe como resolver, os tratamento de erros me ajudou bastante a enchegar o código de maneira diferente e ficar mais atento a cada codificação.

## Aspecto que ainda precisa ser aprimorado

- Montar os teste de forma eficiênte
- Tratar os erros do código de maneira simples
- Prestar atenção a cada detalhe do código
- Organizar o código de maneira simples e objetiva 