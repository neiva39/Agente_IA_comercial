import streamlit as st
from fpdf import FPDF

# Função de simulação da proposta
def gerar_proposta(nome, produto, necessidades):
    return f"""
Proposta Comercial Simulada

Cliente: {nome}
Produto: {produto}
Necessidades: {necessidades}

Nossa equipe analisou suas necessidades e desenvolveu uma solução personalizada para garantir os melhores resultados. Estamos à disposição para iniciar o projeto imediatamente e oferecer suporte total durante toda a implementação.
"""

# Função para gerar PDF
def gerar_pdf(proposta_texto, nome_arquivo="proposta.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    for linha in proposta_texto.split("\n"):
        pdf.multi_cell(0, 8, linha)
    pdf.output(nome_arquivo)
    return nome_arquivo

# Interface Streamlit
st.title("Agente IA Comercial — Daten")
st.write("Preencha os dados abaixo para gerar uma proposta comercial automática:")

nome = st.text_input("Nome do cliente")
produto = st.text_input("Produto de interesse")
necessidades = st.text_area("Necessidades do cliente")

if st.button("Gerar Proposta"):
    if nome and produto and necessidades:
        proposta = gerar_proposta(nome, produto, necessidades)
        st.subheader("Proposta Gerada")
        st.write(proposta)

        # Botão para baixar PDF
        pdf_arquivo = gerar_pdf(proposta)
        with open(pdf_arquivo, "rb") as f:
            st.download_button(
                label="📄 Baixar Proposta em PDF",
                data=f,
                file_name=pdf_arquivo,
                mime="application/pdf"
            )
    else:
        st.warning("Por favor, preencha todos os campos!")