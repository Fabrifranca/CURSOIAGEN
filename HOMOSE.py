import streamlit as st

# Configuração da página
st.set_page_config(page_title="Analisador de Gastos")
st.title("Analisador de Gastos Pessoais")
st.write("Registre seus gastos e veja para onde seu dinheiro está indo!")

# Variáveis (lista para guardar os gastos)
if "gastos" not in st.session_state:
    st.session_state.gastos = []

# Formulário para adicionar gasto
st.subheader("Adicionar novo gasto")

categorias = ["Alimentação", "Transporte", "Moradia", "Saúde", "Lazer", "Outros"]
categoria = st.selectbox("Categoria", categorias)
descricao = st.text_input("Descrição (ex: almoço, uber...)")
valor = st.number_input("Valor (R$)", min_value=0.0, format="%.2f")

if st.button("Adicionar gasto"):
    if valor > 0 and descricao != "":
        gasto = {"categoria": categoria, "descricao": descricao, "valor": valor}
        st.session_state.gastos.append(gasto)
        st.success(f"Gasto de R$ {valor:.2f} adicionado!")
    else:
        st.warning("Preencha a descrição e um valor maior que zero.")

# Análise e relatório
if len(st.session_state.gastos) > 0:
    st.subheader("Relatório de Gastos")

    # Calcula total geral
    total = 0
    for gasto in st.session_state.gastos:
        total = total + gasto["valor"]

    st.metric("Total gasto", f"R$ {total:.2f}")

    # Agrupa por categoria usando dicionário
    por_categoria = {}
    for gasto in st.session_state.gastos:
        cat = gasto["categoria"]
        if cat not in por_categoria:
            por_categoria[cat] = 0
        por_categoria[cat] = por_categoria[cat] + gasto["valor"]

    # Gráfico de barras
    st.bar_chart(por_categoria)

    # Tabela de gastos
    st.subheader("Todos os gastos")
    for gasto in st.session_state.gastos:
        percentual = (gasto["valor"] / total) * 100
        st.write(f"**{gasto['categoria']}** | {gasto['descricao']} | R$ {gasto['valor']:.2f} ({percentual:.1f}%)")

    # Maior gasto
    maior = st.session_state.gastos[0]
    for gasto in st.session_state.gastos:
        if gasto["valor"] > maior["valor"]:
            maior = gasto

    st.info(f"Seu maior gasto foi **{maior['descricao']}** com R$ {maior['valor']:.2f}")

    # Botão para limpar
    if st.button("Limpar todos os gastos"):
        st.session_state.gastos = []
        st.rerun()

else:
    st.info("Nenhum gasto registrado ainda. Adicione seu primeiro gasto acima!")