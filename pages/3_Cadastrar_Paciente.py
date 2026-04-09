import streamlit as st

# Título da página
st.header("👤 Cadastro de Novo Paciente")
st.markdown("Preencha as informações abaixo para registrar o paciente no sistema.")

# Garante que a lista de pacientes exista (Prevenção de erros)
if 'lista_pacientes' not in st.session_state:
    st.session_state.lista_pacientes = []

# Formulário de Cadastro (Passo 4 e 5 da sua atividade)
with st.form("form_paciente", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        nome_pac = st.text_input("Nome Completo")
        cpf_pac = st.text_input("CPF (apenas números)")
        
    with col2:
        data_nasc = st.date_input("Data de Nascimento")
        sexo = st.selectbox("Sexo", ["Masculino", "Feminino", "Outro", "Não informado"])

    endereco = st.text_input("Endereço Residencial")
    sintomas = st.text_area("Relato de Sintomas / Motivo da Consulta")

    # Botão de salvar
    btn_finalizar = st.form_submit_button("Finalizar Cadastro")

    if btn_finalizar:
        if nome_pac and cpf_pac:
            # Criando o dicionário com os dados
            novo_paciente = {
                "nome": nome_pac,
                "cpf": cpf_pac,
                "nascimento": data_nasc,
                "sexo": sexo,
                "sintomas": sintomas
            }
            # Salvando na lista global
            st.session_state.lista_pacientes.append(novo_paciente)
            
            st.success(f"✅ Paciente **{nome_pac}** cadastrado com sucesso!")
            st.balloons() # Efeito visual comemorativo
        else:
            st.error("⚠️ Por favor, preencha os campos obrigatórios (Nome e CPF).")

# --- Visualização Opcional (Passo 6: Clareza) ---
if st.session_state.lista_pacientes:
    st.divider()
    st.subheader("📋 Pacientes Recém-Cadastrados")
    for pac in st.session_state.lista_pacientes[-3:]: # Mostra os últimos 3
        st.write(f"**Nome:** {pac['nome']} | **CPF:** {pac['cpf']}")