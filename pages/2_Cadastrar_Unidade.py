import streamlit as st

st.header("🏢 Novo Posto de Saúde")
with st.form("form_posto"):
    nome_p = st.text_input("Nome da Unidade")
    bairro_p = st.text_input("Bairro")
    if st.form_submit_button("Salvar Unidade"):
        if nome_p and bairro_p:
            st.session_state.lista_postos.append({"nome": nome_p, "bairro": bairro_p, "horario": "08:00-17:00", "especialidade": "Geral"})
            st.success("Unidade cadastrada!")