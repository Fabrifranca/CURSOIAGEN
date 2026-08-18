import streamlit as st 

st.title("Botões e Checkboxes")

# Botão
if st.button("Clique aqui"):
    st.write("Botão foi clicado!")
    st.snow()      # Animação de neve
    st.balloons()  # Animação de balões

# Checkbox - FORA do botão
mostrar_mensagem = st.checkbox("Mostrar mensagem secreta")
if mostrar_mensagem:
    st.write("Esta é a mensagem secreta!")

# Radio buttons - FORA do botão
opcao = st.radio(
    "Escolha uma opção",
    ["Opção 1", "Opção 2", "Opção 3"]
)
st.write(f"Você escolheu: {opcao}")