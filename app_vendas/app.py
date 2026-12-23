import os
import uuid

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()

LANGFLOW_API_URL = os.getenv("LANGFLOW_API_URL", "").strip()
LANGFLOW_API_KEY = os.getenv("LANGFLOW_API_KEY", "").strip()


def consultar_agente(pergunta: str, session_id: str) -> str:
    if not LANGFLOW_API_URL or "COLE_SEU_FLOW_ID_AQUI" in LANGFLOW_API_URL:
        return (
            "⚠️ Configure `LANGFLOW_API_URL` no arquivo `.env` com a URL "
            "copiada do Langflow."
        )

    headers = {"Content-Type": "application/json"}
    if LANGFLOW_API_KEY:
        headers["x-api-key"] = LANGFLOW_API_KEY

    payload = {
        "input_value": pergunta,
        "output_type": "chat",
        "input_type": "chat",
        "session_id": session_id,
    }

    try:
        resposta_http = requests.post(
            LANGFLOW_API_URL,
            json=payload,
            headers=headers,
            timeout=60,
        )
        resposta_http.raise_for_status()
        dados = resposta_http.json()
        return dados["outputs"][0]["outputs"][0]["results"]["message"]["text"]
    except requests.Timeout:
        return "⚠️ O Langflow não respondeu dentro de 60 segundos."
    except requests.RequestException as erro:
        detalhe = (
            erro.response.text
            if erro.response is not None
            else str(erro)
        )
        return f"⚠️ Erro ao consultar o Langflow: {detalhe}"
    except (KeyError, IndexError, TypeError, ValueError) as erro:
        return (
            "⚠️ O Langflow respondeu em formato inesperado "
            f"({erro.__class__.__name__}: {erro})."
        )


st.set_page_config(
    page_title="Copiloto de Vendas - Databricks RAG",
    page_icon="📊",
    layout="centered",
)

st.title("📊 Consulta Inteligente de Pedidos")
st.caption("1.000 PDFs no Databricks Vector Search • Agente GPT-4 via Langflow")

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Olá! Pergunte sobre clientes, vendedores, produtos ou "
                "observações dos 1.000 pedidos de venda."
            ),
        }
    ]

with st.sidebar:
    st.header("Sessão")
    st.code(st.session_state.session_id[:8])
    if st.button("Nova Conversa", use_container_width=True):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()

for mensagem in st.session_state.messages:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

if prompt := st.chat_input(
    "Ex: Quais pedidos de Maringá exigem entrega refrigerada?"
):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analisando pedidos no Databricks..."):
            resposta = consultar_agente(prompt, st.session_state.session_id)
            st.markdown(resposta)

    st.session_state.messages.append(
        {"role": "assistant", "content": resposta}
    )
