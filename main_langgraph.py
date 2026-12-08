import asyncio
import os
from typing import Literal, TypedDict

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableConfig
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph

# Carrega as variáveis de ambiente e recupera a chave da API
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY") 

# Configura o modelo de linguagem utilizado pelos consultores
modelo = ChatOpenAI(
    model="gpt-5.5",
    temperature=0.5,
    api_key=api_key
)

# Define o comportamento do consultor especializado em praias
prompt_consultor_praia = ChatPromptTemplate.from_messages(
    [
        ("system", "Apresente-se como Sra Praia. Você é uma especialista em viagens com destinos para Praia"),
        ("human", "{query}")
    ]
)

# Define o comportamento do consultor especializado em montanhas
# e atividades ao ar livre
prompt_consultor_montanha = ChatPromptTemplate.from_messages(
    [
        ("system", "Apresente-se como Sr Montanha. Você é uma especialista em viagens com destinos para Montanhas e atividades Outdoor"),
        ("human", "{query}")
    ]
)

# Cria as cadeias de processamento de cada consultor,
# conectando o prompt, o modelo e o conversor da resposta para texto
cadeia_praia = prompt_consultor_praia | modelo | StrOutputParser()
cadeia_montanha = prompt_consultor_montanha | modelo | StrOutputParser()

# Define as possíveis categorias de destino que o roteador pode retornar
class Rota(TypedDict):
    destino:Literal["praia", "montanha"]

# Define o prompt responsável por identificar a categoria
# de destino com base na solicitação do usuário
prompt_roteador = ChatPromptTemplate.from_messages(
    [
        ("system", "Responda apenas praia ou montanha"),
        ("human", "{query}")
    ]
)

# Cria o roteador utilizando uma saída estruturada
# para identificar qual consultor deverá atender à solicitação
roteador = prompt_roteador | modelo.with_structured_output(Rota)

# Define a estrutura do estado compartilhado entre os nós do grafo
# contendo a pergunta, o destino identificado e a resposta
class Estado(TypedDict):
    query:str
    destino: Rota
    resposta:str

# Nó responsável por analisar a pergunta e identificar
# a categoria de destino de forma assíncrona
async def no_roteador(estado: Estado, config=RunnableConfig):
    return {"destino": await roteador.ainvoke({"query":estado["query"]}, config)}

# Nó responsável por executar a cadeia do consultor de praias
async def no_praia(estado: Estado, config=RunnableConfig):
    return {"resposta": await cadeia_praia.ainvoke({"query":estado["query"]}, config)}

# Nó responsável por executar a cadeia do consultor de montanhas
async def no_montanha(estado: Estado, config=RunnableConfig):
    return {"resposta": await cadeia_montanha.ainvoke({"query":estado["query"]}, config)}

# Função responsável por escolher o próximo nó do grafo
# de acordo com o destino identificado pelo roteador
def escolher_no(estado:Estado)->Literal["praia", "montanha"]:
    return "praia" if estado["destino"]["destino"] == "praia" else "montanha"

# Inicializa o grafo utilizando a estrutura de estado definida
grafo = StateGraph(Estado)

# Adiciona os nós responsáveis pelo roteamento e pelos consultores
grafo.add_node("rotear", no_roteador)
grafo.add_node("praia", no_praia)
grafo.add_node("montanha", no_montanha)

# Define o roteador como o primeiro nó a ser executado
grafo.add_edge(START, "rotear")

# Define o fluxo condicional que direciona a pergunta
# para o consultor mais adequado
grafo.add_conditional_edges("rotear", escolher_no)

# Encerra o fluxo após a execução do consultor selecionado
grafo.add_edge("praia", END)
grafo.add_edge("montanha", END)

# Compila o grafo para permitir sua execução
app = grafo.compile()

# Função principal responsável por executar uma consulta de teste
# e apresentar a resposta do consultor selecionado
async def main():
    resposta = await app.ainvoke(
        {"query": "Quero escalar montanhas no sul do Brasil"}
    )
    print(resposta["resposta"])


# Executa a função principal utilizando programação assíncrona
asyncio.run(main())