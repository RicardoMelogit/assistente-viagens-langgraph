# Assistente de Viagens com LangGraph

## Sobre o projeto

Este projeto consiste no desenvolvimento de um assistente de
inteligência artificial especializado em viagens, utilizando
LangChain e LangGraph para a construção e orquestração de
fluxos inteligentes.

A aplicação utiliza um modelo de linguagem para interpretar
a solicitação do usuário e direcioná-la automaticamente para
o consultor mais adequado.

Nesta implementação, foram definidos dois consultores
especializados:

- Sra. Praia: especialista em viagens com destinos litorâneos.
- Sr. Montanha: especialista em viagens para montanhas e
  atividades ao ar livre.

O objetivo do projeto é demonstrar como diferentes assistentes
especializados podem ser organizados em uma arquitetura
utilizando grafos, estados compartilhados e roteamento
condicional.

Apesar de utilizar o turismo como caso de uso, a arquitetura
pode ser adaptada para diferentes segmentos de negócio.

## Problema de negócio

Empresas que atuam com atendimento ao cliente frequentemente
recebem solicitações relacionadas a diferentes áreas,
produtos e serviços.

Um único assistente genérico pode não ser a melhor solução
para atender demandas que exigem conhecimentos ou instruções
específicas.

A proposta deste projeto é demonstrar uma arquitetura capaz
de interpretar uma solicitação e direcioná-la automaticamente
para um assistente especializado, de acordo com o contexto
identificado.

Essa abordagem permite organizar responsabilidades e
personalizar o atendimento para diferentes tipos de demanda.

## Objetivos

- Integrar modelos de linguagem utilizando LangChain.
- Construir fluxos inteligentes utilizando LangGraph.
- Implementar roteamento condicional baseado em LLMs.
- Utilizar saídas estruturadas para tomada de decisão.
- Definir assistentes com diferentes especialidades.
- Gerenciar estados compartilhados entre os nós do grafo.
- Utilizar programação assíncrona.
- Demonstrar uma arquitetura adaptável a diferentes negócios.

## O que é LangGraph?

LangGraph é uma biblioteca utilizada para construir e
orquestrar aplicações de inteligência artificial baseadas
em grafos.

Sua estrutura permite organizar diferentes etapas de
processamento por meio de nós, conexões e estados
compartilhados.

Diferentemente de um fluxo estritamente linear, uma
arquitetura baseada em grafos permite definir caminhos
condicionais, direcionando a execução de acordo com
as informações processadas durante o fluxo.

Neste projeto, o LangGraph é utilizado para direcionar
as solicitações dos usuários para diferentes consultores
especializados.

## Arquitetura do projeto

A arquitetura é composta por um roteador inteligente,
dois consultores especializados e um estado compartilhado.

```mermaid
flowchart TD
    A[Início] --> B[Pergunta do usuário]
    B --> C[Roteador inteligente - LLM]
    C --> D{Categoria do destino}
    D -->|Praia| E[Consultora Sra. Praia]
    D -->|Montanha| F[Consultor Sr. Montanha]
    E --> G[Resposta ao usuário]
    F --> G
    G --> H[Fim]
```

## Funcionamento da aplicação

### 1. Entrada da solicitação

O usuário informa uma pergunta ou descreve o tipo de
viagem que deseja realizar.

A solicitação é armazenada no estado compartilhado
do grafo.

### 2. Roteamento inteligente

O roteador utiliza um modelo de linguagem para interpretar
a solicitação e identificar a categoria de destino.

A resposta do roteador é estruturada utilizando TypedDict,
permitindo retornar uma das duas categorias definidas:

- Praia
- Montanha

### 3. Roteamento condicional

O LangGraph utiliza a categoria identificada para definir
qual nó deverá ser executado.

Caso a solicitação esteja relacionada a praias, o fluxo
é direcionado para a consultora Sra. Praia.

Caso esteja relacionada a montanhas ou atividades ao
ar livre, o fluxo é direcionado para o consultor Sr. Montanha.

### 4. Geração da resposta

Cada consultor possui um prompt específico que define
sua especialidade e seu comportamento.

O consultor selecionado recebe a pergunta original
e utiliza o modelo de linguagem para gerar uma resposta
de acordo com sua especialidade.

### 5. Finalização

A resposta é armazenada no estado compartilhado e
apresentada ao usuário, encerrando o fluxo de execução.

## Estado compartilhado

O estado permite compartilhar informações entre os
diferentes nós do grafo durante a execução.

| Campo | Finalidade |
|---|---|
| query | Solicitação original do usuário |
| destino | Categoria identificada pelo roteador |
| resposta | Resposta gerada pelo consultor selecionado |

## Componentes da arquitetura

| Componente | Responsabilidade |
|---|---|
| Roteador | Interpretar e classificar a solicitação |
| Consultora de praias | Responder sobre destinos litorâneos |
| Consultor de montanhas | Responder sobre montanhas e atividades ao ar livre |
| Estado | Compartilhar informações durante a execução |
| Arestas condicionais | Definir o caminho de execução |
| Modelo de linguagem | Classificar solicitações e gerar respostas |

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento da aplicação |
| LangChain | Integração com modelos de linguagem |
| LangGraph | Construção e orquestração do grafo |
| OpenAI | Fornecimento do modelo de linguagem |
| GPT-5.5 | Modelo configurado para classificação e geração |
| TypedDict | Definição de estruturas de dados |
| Literal | Restrição das categorias de destino |
| Asyncio | Execução assíncrona |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| LCEL | Composição das cadeias de processamento |

## Configurações da arquitetura

| Parâmetro | Configuração |
|---|---|
| Modelo de linguagem | GPT-5.5 |
| Temperatura | 0.5 |
| Quantidade de consultores | 2 |
| Quantidade de nós | 3 |
| Tipo de roteamento | Condicional |
| Classificação | Baseada em LLM |
| Saída do roteador | Estruturada |
| Tipo de execução | Assíncrona |
| Framework de orquestração | LangGraph |

## Estrutura do projeto

```text
assistente-viagens-langgraph/
│
├── main_langgraph.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado, caso utilize a clonagem do repositório.
- Chave de API da OpenAI.
- Acesso ao modelo de linguagem configurado na aplicação.

### 2. Acessar o diretório do projeto

Após obter os arquivos do repositório, acesse a pasta
do projeto pelo terminal.

```bash
cd assistente-viagens-langgraph
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativação no Windows utilizando Git Bash:

```bash
source .venv/Scripts/activate
```

Ativação no Linux ou macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar a chave da API

Crie um arquivo chamado `.env` na raiz do projeto
e adicione sua chave da API da OpenAI.

```env
OPENAI_API_KEY=sua_chave_aqui
```

A variável de ambiente utilizada no código deve
corresponder ao nome configurado no arquivo `.env`.

A chave da API não deve ser compartilhada ou
publicada no GitHub.

A utilização do modelo de linguagem pode gerar custos
de acordo com o consumo da API.

### 6. Executar a aplicação

```bash
python main_langgraph.py
```

A aplicação executará a pergunta definida na função
principal e apresentará a resposta do consultor
selecionado.

## Exemplos de consultas

### Consultora especializada em praias

- Quero conhecer praias no Nordeste brasileiro.
- Quais são os melhores destinos para uma viagem ao litoral?
- Gostaria de viajar para uma praia tranquila.
- Quais destinos são interessantes para praticar surfe?

### Consultor especializado em montanhas

- Quero escalar montanhas no sul do Brasil.
- Quais destinos são interessantes para praticar trekking?
- Gostaria de conhecer regiões montanhosas.
- Quero realizar atividades ao ar livre durante as férias.

Para realizar uma nova consulta, basta alterar o
conteúdo da variável `query` na função principal.

```python
async def main():
    resposta = await app.ainvoke(
        {"query": "Quero conhecer praias no Nordeste brasileiro"}
    )
    print(resposta["resposta"])
```

## Aplicabilidade em diferentes negócios

A arquitetura utilizada neste projeto não se limita
ao segmento de turismo.

O mesmo conceito de roteamento inteligente pode
ser aplicado em diferentes organizações, substituindo
os consultores e adaptando os prompts, as categorias
e as regras de negócio.

| Segmento | Possíveis assistentes especializados |
|---|---|
| Bancos | Crédito, investimentos e atendimento |
| Varejo | Vendas, entregas e devoluções |
| Recursos Humanos | Benefícios, recrutamento e folha de pagamento |
| Logística | Transporte, estoque e distribuição |
| Cobrança | Negociação, pagamentos e atendimento |
| Seguradoras | Coberturas, sinistros e indenizações |
| Tecnologia | Suporte técnico, infraestrutura e desenvolvimento |
| Educação | Atendimento acadêmico e orientação pedagógica |

A utilização de assistentes especializados permite
organizar responsabilidades e direcionar solicitações
de acordo com as necessidades de cada negócio.

## Limitações da versão atual

Esta versão representa uma implementação inicial
de orquestração de fluxos inteligentes com LangGraph.

- Possui apenas duas categorias de roteamento.
- A consulta é realizada diretamente pelo código Python.
- Não possui memória conversacional.
- Não possui integração com bases de conhecimento externas.
- Não utiliza ferramentas ou APIs externas de turismo.
- Não possui interface gráfica.
- Não possui tratamento específico para solicitações
  fora das categorias disponíveis.
- Não possui métricas automatizadas de avaliação.
- As informações geradas dependem do conhecimento
  do modelo de linguagem e não são verificadas em tempo real.

O fluxo utiliza classificação inteligente e roteamento
condicional, mas ainda não possui planejamento autônomo
ou seleção dinâmica de ferramentas.

## Próximas etapas

Como possibilidades de evolução do projeto, pretendo
implementar:

- Inclusão de novos consultores especializados.
- Tratamento de solicitações fora do escopo.
- Memória conversacional.
- Integração com arquitetura RAG.
- Integração com APIs externas.
- Utilização de ferramentas especializadas.
- Tratamento de erros e exceções.
- Interface para interação com o usuário.
- Avaliação e monitoramento das respostas.
- Evolução para uma arquitetura de agentes de IA
  com maior autonomia.

## Conhecimentos aplicados

Durante o desenvolvimento deste projeto, foram
aplicados conceitos de:

- Inteligência artificial generativa.
- Large Language Models (LLMs).
- Engenharia de prompts.
- Saídas estruturadas.
- Tipagem de dados em Python.
- Programação assíncrona.
- Orquestração de fluxos inteligentes.
- Arquitetura baseada em grafos.
- Roteamento condicional.
- Gerenciamento de estados compartilhados.
- Especialização de assistentes.
- Composição de pipelines de inteligência artificial.
- Integração com APIs.
- Gerenciamento de variáveis de ambiente.

## Status do projeto

Em desenvolvimento.

Este projeto faz parte do meu processo de formação
em Engenharia de LLMs e Agentes de Inteligência
Artificial, com foco na aplicação dessas tecnologias
na resolução de problemas de negócio.

## Autor

Ricardo Oliveira Melo

Estudante de tecnologia com foco em Dados, Inteligência
Artificial, Engenharia de LLMs e desenvolvimento de
soluções aplicadas a negócios.