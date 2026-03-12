# ⛽ Comparador de Combustível - Araraquara (SP)

Este projeto é uma ferramenta de análise de dados em tempo real (ou near real-time) desenvolvida para auxiliar motoristas da cidade de Araraquara/SP na escolha do combustível mais econômico, utilizando dados oficiais da ANP (Agência Nacional do Petróleo).



## 🎯 Objetivo
O projeto resolve um problema cotidiano: a volatilidade dos preços de combustíveis. Ele automatiza a leitura de planilhas complexas da ANP, realiza o saneamento dos dados e apresenta uma interface interativa para comparação baseada na eficiência energética (Regra dos 70%).

## 🛠️ Tecnologias Utilizadas
- **Python 3.13**: Linguagem base para o processamento.
- **Pandas**: Manipulação de DataFrames, filtragem de dados e tratamento de outliers.
- **Streamlit**: Framework para criação do dashboard web interativo.
- **Openpyxl**: Engine para leitura de arquivos Excel (.xlsx).

## 🚀 Funcionalidades Implementadas
- **Limpeza de Dados (Data Cleaning)**: Tratamento de cabeçalhos institucionais, remoção de preços inconsistentes (outliers) e preenchimento de nomes de postos faltantes.
- **Lógica de Decisão**: Cálculo automático da paridade entre Etanol e Gasolina.
- **Visualização por Bairro**: Gráfico de barras dinâmico que mostra a média de preços por região de Araraquara.
- **Filtro Interativo**: Seletor de combustível para atualização em tempo real dos gráficos.

## 📊 Como rodar o projeto
1. Clone o repositório:
   ```bash
   git clone [https://github.com/](https://github.com/)[miguelmantoani]/[Comparador-de-precos-combustivel].git

2. Crie e ative seu ambiente virtual:
     ```bash
     python -m venv venv
    .\venv\Scripts\activate

3. Instale as dependências:
     ```bash
     pip install -r requirements.txt

4. Execute o app:
    ```bash
    streamlit run app.py

🧑‍💻 Autor
Miguel Ferreira Mantoani

Graduando em Ciência da Computação (2026)

https://github.com/miguelmantoani

https://www.linkedin.com/in/miguel-ferreira-mantoani-39a77b245/
