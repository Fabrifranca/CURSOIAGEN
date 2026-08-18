import streamlit as st

st.title("App interativo")

# Input de texto 

nome = st.text_input("Qual é o seu nome")
if nome:
    st.write(f"Olá, {nome}! Bem vindo(a)!")

# Slider
idade = st.slider("Qual é a sua idade?", 0,100, 25)
st.write(f"Você tem {idade} anos")

#Select box 
cor_favorita = st.selectbox(
    "Qual é a sua cor favorita?",
    ["Vermelho", "Azul", "Verde", "Amarelo"]
)
st.write(f"Sua cor favorita é {cor_favorita} ")