import streamlit as st

st.set_page_config(page_title="Socorro Já", page_icon="🏥", layout="wide")

# --- BANCO DE DADOS CENTRALIZADO ---
# Colocamos aqui para que todas as páginas enxerguem os mesmos postos
if 'lista_postos' not in st.session_state:
    st.session_state.lista_postos = [
        {"nome": "UBS República", "bairro": "Centro", "endereco": "Praça da República", "horario": "07h-19h"},
        {"nome": "AMA Santa Cecília", "bairro": "Santa Cecilia", "endereco": "Rua Vitorino Carmilo", "horario": "24h"},
        {"nome": "UBS Vila Mariana", "bairro": "Vila Mariana", "endereco": "Rua Dr. Diogo de Faria", "horario": "07h-18h"},
        {"nome": "UBS Pinheiros", "bairro": "Pinheiros", "endereco": "Av. Frederico Hermann Júnior", "horario": "07h-19h"},
        {"nome": "UBS Lapa", "bairro": "Lapa", "endereco": "Rua George Smith", "horario": "07h-18h"},
        {"nome": "UBS Santana", "bairro": "Santana", "endereco": "Rua Conselheiro Saraiva", "horario": "07h-19h"},
        {"nome": "UBS Rudge Ramos", "bairro": "Rudge Ramos", "endereco": "Rua Aurá", "horario": "07h-19h"},
        {"nome": "UBS Planalto", "bairro": "Planalto", "endereco": "Rua Oragnof", "horario": "08h-21h"},
    ]

if 'lista_pacientes' not in st.session_state:
    st.session_state.lista_pacientes = []

st.title("🏥 Bem-vindo ao Sistema Socorro Já")
st.markdown("### Selecione uma opção no menu lateral para começar.")
st.info("O sistema já conta com unidades pré-cadastradas em diversas regiões de São Paulo.")