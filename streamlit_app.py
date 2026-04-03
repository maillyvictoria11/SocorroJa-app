import streamlit as st

# Configuração da página
st.set_page_config(page_title="Socorro Já", page_icon="🏥")

# Título do App
st.title("🏥 Socorro Já - Sistema Integrado")

# --- BANCO DE DADOS (SESSION STATE) ---
if 'lista_postos' not in st.session_state:
    st.session_state.lista_postos = [
        {"nome": "UBS Vila Dayse", "bairro": "Parque Sao Diogo", "horario": "08:00-17:00", "especialidade": "Geral"},
        {"nome": "UBS Planalto", "bairro": "Planalto", "horario": "08:00-21:00", "especialidade": "Geral"},
        {"nome": "UBS Caminho do Mar", "bairro": "Rudge Ramos", "horario": "07:00-19:00", "especialidade": "Geral"}
    ]

if 'lista_pacientes' not in st.session_state:
    st.session_state.lista_pacientes = []

# --- CRIAÇÃO DAS TRÊS ABAS ---
aba_busca, aba_cad_posto, aba_cad_paciente = st.tabs([
    "🔍 Localizar Postos", 
    "🏢 Cadastrar Unidade", 
    "👤 Cadastrar Paciente"
])

# --- ABA 1: BUSCA DE POSTOS ---
with aba_busca:
    st.header("Encontre a Unidade mais Próxima")
    meu_bairro = st.text_input("Em qual bairro você está?", placeholder="Ex: Rudge Ramos...")
    
    if st.button("Localizar agora"):
        if meu_bairro:
            resultados = [p for p in st.session_state.lista_postos if meu_bairro.lower() in p['bairro'].lower()]
            if resultados:
                for posto in resultados:
                    with st.expander(f"📍 {posto['nome']}"):
                        st.write(f"**Bairro:** {posto['bairro']} | **Horário:** {posto['horario']}")
            else:
                st.warning("Nenhum posto encontrado.")

# --- ABA 2: CADASTRO DE POSTO ---
with aba_cad_posto:
    st.header("Novo Posto de Saúde")
    with st.form("form_posto"):
        nome_p = st.text_input("Nome da Unidade")
        bairro_p = st.text_input("Bairro")
        if st.form_submit_button("Salvar Unidade"):
            if nome_p and bairro_p:
                st.session_state.lista_postos.append({"nome": nome_p, "bairro": bairro_p, "horario": "08:00-17:00", "especialidade": "Geral"})
                st.success("Unidade cadastrada!")

# --- ABA 3: CADASTRO DE PACIENTE (NOVA!) ---
with aba_cad_paciente:
    st.header("Ficha do Paciente")
    st.info("Preencha os dados do cidadão para atendimento.")
    
    with st.form("form_paciente"):
        col1, col2 = st.columns(2)
        with col1:
            nome_pac = st.text_input("Nome Completo")
            cpf_pac = st.text_input("CPF (apenas números)")
        with col2:
            data_nasc = st.date_input("Data de Nascimento")
            sexo = st.selectbox("Sexo", ["Masculino", "Feminino", "Outro"])
        
        endereco = st.text_input("Endereço Residencial")
        sintomas = st.text_area("Relato de Sintomas / Observações")
        
        btn_paciente = st.form_submit_button("Finalizar Cadastro do Paciente")
        
        if btn_paciente:
            if nome_pac and cpf_pac:
                dados_paciente = {
                    "nome": nome_pac,
                    "cpf": cpf_pac,
                    "nascimento": data_nasc,
                    "sintomas": sintomas
                }
                st.session_state.lista_pacientes.append(dados_paciente)
                st.balloons() # Efeito visual de sucesso
                st.success(f"✅ Paciente {nome_pac} cadastrado com sucesso!")
                st.write(f"Total de pacientes na fila: {len(st.session_state.lista_pacientes)}")
            else:
                st.error("Por favor, preencha Nome e CPF.")
