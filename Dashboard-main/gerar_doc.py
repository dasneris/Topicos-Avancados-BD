from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Documentacao do Projeto: Dashboard Locadora', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Pagina {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 6, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 5, body)
        self.ln()

# Instanciação do PDF
pdf = PDF()
pdf.add_page()

# --- CONTEÚDO DO RELATÓRIO ---

# 1. Introdução
pdf.chapter_title('1. Visao Geral do Projeto')
pdf.chapter_body(
    "Este projeto consiste em um Dashboard interativo desenvolvido em Python (Streamlit) "
    "para a gestao de uma Locadora de Veiculos. O objetivo e permitir a analise de frota, "
    "clientes e performance financeira atraves de graficos dinamicos."
)

# 2. Estrutura de Dados
pdf.chapter_title('2. Estrutura de Dados e Arquivos')
texto_dados = (
    "O sistema baseia-se em arquivos CSV processados pela biblioteca Pandas:\n\n"
    "- client.csv: Contem o cadastro de clientes (ID, Nome, CPF, Email).\n"
    "- vehicle_0.csv: Contem a frota (Marca, Modelo, Placa, Status, Categoria).\n"
    "- locacoes.csv (Gerado): Arquivo criado via script para simular o historico de alugueis, "
    "cruzando os IDs de clientes e veiculos para gerar datas e valores financeiros coerentes."
)
pdf.chapter_body(texto_dados)

# 3. Tecnologias
pdf.chapter_title('3. Tecnologias Utilizadas')
texto_tech = (
    "- Python: Linguagem principal.\n"
    "- Streamlit: Framework para construcao da interface web.\n"
    "- Pandas: Manipulacao e limpeza de dados (ETL).\n"
    "- Plotly: Biblioteca para graficos interativos e visuais modernos."
)
pdf.chapter_body(texto_tech)

# 4. Solucao de Problemas
pdf.chapter_title('4. Correcoes Realizadas')
texto_correcoes = (
    "Durante o desenvolvimento, identificou-se que o arquivo original 'client_0.csv' nao continha "
    "dados de locacao validos, mas sim uma lista generica de pessoas. \n\n"
    "Acoes tomadas:\n"
    "1. Criacao do script 'gerar_dados.py' para fabricar uma base de locacoes realista.\n"
    "2. Atualizacao do 'dash.py' para leitura automatica de colunas.\n"
    "3. Implementacao de graficos Plotly para melhor visualizacao executiva."
)
pdf.chapter_body(texto_correcoes)

# 5. Como Executar
pdf.chapter_title('5. Instrucoes de Execucao')
texto_instrucoes = (
    "Para rodar o projeto em sua maquina local:\n\n"
    "1. Instale as dependencias: pip install streamlit pandas plotly fpdf\n"
    "2. Gere os dados: python gerar_dados.py\n"
    "3. Inicie o dashboard: streamlit run dash.py\n"
)
pdf.chapter_body(texto_instrucoes)

# Salvar
pdf.output("Documentacao_Projeto_Locadora.pdf")
print("PDF gerado com sucesso: 'Documentacao_Projeto_Locadora.pdf'")