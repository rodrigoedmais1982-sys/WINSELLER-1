import streamlit as st
import pandas as pd
from shopee_api import ShopeeAPI

st.set_page_config(page_title="WinSeller", layout="wide")

st.title("🚀 WinSeller - Painel de Pedidos Shopee")

st.sidebar.header("Configuração da Conta")

if "accounts" not in st.session_state:
    st.session_state.accounts = {}

# Login Shopee
if st.sidebar.button("➕ Conectar nova conta Shopee"):
    st.info("Fluxo de autenticação OAuth Shopee seria iniciado aqui.")

# Upload manual
uploaded_file = st.sidebar.file_uploader("📂 Importar pedidos (CSV/XLSX)", type=["csv", "xlsx"])
if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    st.session_state["orders"] = df
    st.success("Pedidos importados com sucesso!")

# Exibir pedidos
if "orders" in st.session_state:
    st.subheader("📦 Pedidos Importados")
    st.dataframe(st.session_state["orders"], use_container_width=True)

    st.subheader("💰 Estimativa de Recebíveis")
    df = st.session_state["orders"].copy()
    if "Preço Acordado" in df.columns and "Quantidade" in df.columns:
        df["Faturamento"] = df["Preço Acordado"] * df["Quantidade"]
        df["Taxa Shopee (20%)"] = df["Faturamento"] * 0.20
        df["Taxa Fixa (R$4/unidade)"] = df["Quantidade"] * 4
        df["Líquido Estimado"] = df["Faturamento"] - df["Taxa Shopee (20%)"] - df["Taxa Fixa (R$4/unidade)"]
        st.dataframe(df[["Preço Acordado", "Quantidade", "Faturamento", "Líquido Estimado"]], use_container_width=True)
    else:
        st.warning("As colunas 'Preço Acordado' e 'Quantidade' são necessárias.")

else:
    st.warning("Nenhum pedido importado ainda.")