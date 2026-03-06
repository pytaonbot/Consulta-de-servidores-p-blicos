import streamlit as st
import pandas as pd
import json

# carregar json
with open("folhapagamento.json", "r", encoding="utf-8") as file:
    dados = json.load(file)

# transformar em dataframe
df = pd.DataFrame(dados)

st.title("Consulta de Servidores - Ananindeua")

# escolher tipo de busca
filtro = st.selectbox(
    "Pesquisar por:",
    ["NomeServidor", "Matricula", "Lotacao"]
)

# campo de busca
busca = st.text_input("Digite sua pesquisa")

if busca:
    resultado = df[df[filtro].astype(str).str.contains(busca, case=False)]

    if not resultado.empty:
        st.dataframe(resultado)
    else:
        st.warning("Nenhum resultado encontrado")