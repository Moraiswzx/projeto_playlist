import streamlit as st
import json

with open("playlist.json",  "r", encoding='utf-8') as f: 
    dados = json.load(f)

#------------------------- SIDEBAR
st.sidebar.title("PH do SERRÃO")
st.sidebar.image("image.png") # para quem tem imagewm

estilo = st.sidebar.selectbox("Escolha op estilo:", dados['Estilo'].keys())
artista = st.sidebar.selectbox("Escolha o artista:", dados['Estilo'][estilo]['Artistas'].keys())
#----------------------- BODY
st.title(artista)

video, sobre = st.tabs(["Video", "Sobre"])

with video:
    st.video(dados['Estilo'][estilo]['Artistas'][artista]['musica'])

with sobre:
    nome_arquivo = dados['Estilo'][estilo]['Artistas'][artista]['sobre']
    with open(nome_arquivo, 'r', encoding='utf-8') as f:
        texto = f.read()

    st.markdown(texto)