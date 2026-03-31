import streamlit as st
import pandas as pd
import os

# Nome do arquivo de banco de dados
DB_FILE = 'clientes.csv'

# Função para carregar ou criar o CSV
def carregar_dados():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    else:
        return pd.DataFrame(columns=['Nome', 'E-mail', 'Telefone'])

# Interface do App
st.set_page_config(page_title="Cadastro de Clientes", layout="centered")
st.title("📂 Cadastro de Clientes")

# Formulário de entrada
with st.form(key='form_cadastro', clear_on_submit=True):
    nome = st.text_input("Nome Completo")
    email = st.text_input("E-mail")
    telefone = st.text_input("Telefone")
    botao_enviar = st.form_submit_button("Salvar Cliente")

if botao_enviar:
    if nome and email:
        # Criar novo registro
        novo_dado = pd.DataFrame([[nome, email, telefone]], columns=['Nome', 'E-mail', 'Telefone'])
        
        # Carregar existentes e salvar
        dados_atuais = carregar_dados()
        dados_atualizados = pd.concat([dados_atuais, novo_dado], ignore_index=True)
        dados_atualizados.to_csv(DB_FILE, index=False)
        
        st.success(f"Cliente {nome} cadastrado com sucesso!")
    else:
        st.error("Por favor, preencha o Nome e o E-mail.")

# Exibir a lista de cadastrados
st.divider()
st.subheader("Clientes Cadastrados")
df = carregar_dados()
st.dataframe(df, use_container_width=True)

