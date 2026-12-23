# Copiloto de Vendas

## Visão executiva

O Copiloto de Vendas oferece uma interface conversacional para consultar
informações de pedidos em linguagem natural. Seu objetivo é facilitar a
localização de informações comerciais sem exigir que o usuário pesquise
manualmente nos documentos.

A solução é apresentada para consulta a uma base de 1.000 PDFs de pedidos,
com busca no Databricks Vector Search e um agente GPT-4 no Langflow. A
disponibilidade desses recursos depende da configuração do fluxo e dos
serviços externos.

## Funcionalidades

- Consulta sobre clientes, vendedores, produtos e observações dos pedidos.
- Interface de chat com histórico durante a sessão.
- Criação de uma nova conversa com identificador de sessão próprio.
- Comunicação com o fluxo do Langflow por API, com suporte a chave de acesso.
- Exibição de mensagens para falhas de conexão, tempo limite e respostas
  inesperadas da API.

## Ferramentas utilizadas

- **Python:** desenvolvimento da aplicação.
- **Streamlit:** interface web e gerenciamento da sessão de conversa.
- **Langflow:** execução do fluxo do agente acessado pela aplicação.
- **Databricks Vector Search e GPT-4:** busca e geração de respostas previstas
  no fluxo apresentado pela aplicação.
- **Requests:** comunicação HTTP com a API do Langflow.
- **python-dotenv:** carregamento das configurações de ambiente.
