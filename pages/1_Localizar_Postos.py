import streamlit as st

st.header("🔍 Localizador de Postos - São Paulo")

# Busca o que o usuário digitou
busca = st.text_input("Em qual bairro de SP você está?", placeholder="Ex: Lapa, Centro, Pinheiros...")

if st.button("Localizar agora"):
    if busca:
        # Procurar na lista central que criamos no app principal
        resultados = [
            p for p in st.session_state.lista_postos 
            if busca.lower() in p['bairro'].lower()
        ]
        
        if resultados:
            st.success(f"Encontramos {len(resultados)} unidade(s) próxima(s):")
            for posto in resultados:
                with st.expander(f"📍 {posto['nome']}"):
                    st.write(f"**Bairro:** {posto['bairro']}")
                    st.write(f"**Endereço:** {posto.get('endereco', 'Não informado')}")
                    st.write(f"**⏰ Horário:** {posto['horario']}")
        else:
            st.error("Nenhuma unidade encontrada para este bairro na base atual.")
    else:
        st.warning("Por favor, digite um bairro.")