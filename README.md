# Agente IA Comercial 

O **Agente IA Comercial** é uma aplicação desenvolvida em **Python** com **Streamlit** que gera propostas comerciais simuladas de forma rápida e automática.  
O sistema foi criado para demonstrar habilidades em **automação**, **desenvolvimento de interfaces** e **geração de PDFs**, sendo ideal para cenários comerciais e entrevistas técnicas.

---

## 🚀 Funcionalidades

- Geração automática de propostas comerciais simuladas
- Interface intuitiva e responsiva com **Streamlit**
- Opção para **baixar a proposta em PDF**
- Entrada personalizada de dados: cliente, produto e necessidades
- Código limpo, organizado e de fácil manutenção

---

## 🛠 Tecnologias Utilizadas

- **Python 3.10+**
- [Streamlit](https://streamlit.io/) → Criação da interface web
- [FPDF](https://pyfpdf.readthedocs.io/) → Geração de arquivos PDF



## 📂 Estrutura do Projeto

Agente_IA_comercial/
│── app_streamlit_final.py # Código principal do projeto
│── README.md # Documentação do projeto
│── proposta.pdf # Arquivo PDF gerado (opcional)
└── requirements.txt # Lista de dependências

---

## 🔧 Instalação e Dependências

### **1. Clone o repositório**
```bash
git clone https://github.com/SEU_USUARIO/Agente_IA_comercial.git
cd Agente_IA_comercial

2. Crie um ambiente virtual (opcional, mas recomendado)
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux / Mac

3. Instale as dependências

Crie um arquivo requirements.txt com o seguinte conteúdo:
streamlit
fpdf
pip install -r requirements.txt

▶️ Como Executar o Projeto

No terminal, execute:
streamlit run app_streamlit_final.py
Após isso, o Streamlit abrirá no navegador com a interface do sistema.

📝 Exemplo de Uso

Preencha os campos:

Nome do cliente → Ex: João Silva

Produto → Ex: Notebook Daten Pro

Necessidades → Ex: Melhor desempenho e suporte técnico dedicado

Clique no botão "Gerar Proposta"

Visualize a proposta gerada automaticamente

Baixe o PDF com um clique

📄 Exemplo de Proposta Gerada
Proposta Comercial Simulada

Cliente: João Silva
Produto: Notebook Daten Pro
Necessidades: Melhor desempenho e suporte técnico dedicado

Nossa equipe analisou suas necessidades e desenvolveu uma solução personalizada para garantir os melhores resultados. Estamos à disposição para iniciar o projeto imediatamente e oferecer suporte total durante toda a implementação.


📄 Dependências

As bibliotecas necessárias estão no arquivo requirements.txt:
streamlit==1.36.0
fpdf==1.7.2

👩‍💻 Autora
Neiviene Costa
Desenvolvedora apaixonada por IA, automação e inovação 🚀


---

### **requirements.txt**
```txt
streamlit==1.36.0
fpdf==1.7.2

📜 Licença

Este projeto é de uso livre para fins de estudo, testes e demonstração.
© 2025 —  Neiviene Costa
---


