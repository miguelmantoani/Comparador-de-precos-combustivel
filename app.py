import pandas as pd  # Biblioteca para manipulação e análise de dados (essencial em CS)
import streamlit as st  # Framework para criar a interface web do seu projeto

# 1. CONFIGURAÇÃO DA PÁGINA
# Define o título que aparece na aba do navegador e o layout (wide usa a largura total da tela)
st.set_page_config(page_title="Combustível Araraquara", layout="wide")

# Exibe um título principal na interface do usuário
st.title("⛽ Comparador de Preços: Araraquara")

# 2. FUNÇÃO DE CARREGAMENTO DE DADOS
# O decorador @st.cache_data evita que o Python precise reler o Excel toda vez que você
# interagir com o site. Ele guarda os dados na memória (cache), tornando o app mais rápido.
@st.cache_data
def carregar_e_limpar_dados():
    # pd.read_excel abre o arquivo. Certifique-se que o nome do arquivo .xlsx está correto aqui.
    df = pd.read_excel("fuel_excel.xlsx", header=9)

    df['FANTASIA'] = df['FANTASIA'].fillna(df['RAZÃO'])

    print("Novas colunas", df.columns.tolist)# Isso vai mostrar os nomes no seu terminal
    
    # 1. Padronização das Colunas Necessárias
    # Vamos usar exatamente os nomes que o seu print mostrou
    col_municipio = 'MUNICÍPIO'
    col_produto = 'PRODUTO'
    col_preco = 'PREÇO DE REVENDA'

    # Limpeza: Remove espaços e garante que Araraquara seja encontrada    
    df[col_municipio] = df[col_municipio].astype(str).str.strip().str.upper()
     # 2. Filtragem
    df_filtrado = df[df[col_municipio] == 'ARARAQUARA'].copy()

    df_filtrado['PREÇO DE REVENDA'] = pd.to_numeric(df_filtrado['PREÇO DE REVENDA'], errors='coerce')

    df_filtrado = df_filtrado[(df_filtrado['PREÇO DE REVENDA'] > 2) & (df_filtrado['PREÇO DE REVENDA'] < 10)]

    return df_filtrado
  
# 3. BLOCO PRINCIPAL (TRY/EXCEPT)
# Usamos try/except para capturar erros. Se o arquivo não existir, o app não "quebra", ele mostra uma mensagem amigável.
try:
    # Chamamos a função de carregamento
    dados_ara = carregar_e_limpar_dados()
    if not dados_ara.empty:
        # 4. FILTRAGEM POR PRODUTO
        # Criamos sub-tabelas apenas para Gasolina e Etanol
        # O parâmetro 'case=False' faz com que ele ignore se está escrito 'Gasolina' ou 'GASOLINA'
        gasolina_df = dados_ara[dados_ara['PRODUTO'].astype(str).str.contains('GASOLINA', case=False, na=False)]
        etanol_df = dados_ara[dados_ara['PRODUTO'].astype(str).str.contains('ETANOL', case=False, na=False)]

        # 5. CÁLCULO DOS MENORES PREÇOS
        # .min() é uma função do pandas que retorna o menor valor de uma coluna específica
        # Verificamos se as tabelas não estão vazias antes de pedir o mínimo
        if not gasolina_df.empty and not etanol_df.empty:
            melhor_gasolina = gasolina_df['PREÇO DE REVENDA'].min()
            melhor_etanol = etanol_df['PREÇO DE REVENDA'].min()

            # 6. INTERFACE: MÉTRICAS
            # st.columns(2) cria duas colunas lado a lado na interface web
            col1, col2 = st.columns(2)

            # st.metric exibe aquele card bonito com o valor em destaque
            with col1:
                st.metric("Menor Preço Gasolina", f"R$ {melhor_gasolina:.2f}")
            with col2:
                st.metric("Menor Preço Etanol", f"R$ {melhor_etanol:.2f}")
    
            # 7. LÓGICA DE NEGÓCIO (A regra dos 70%)
            # Aqui aplicamos a matemática: se o etanol custar até 70% da gasolina, ele compensa.
            relacao = melhor_etanol / melhor_gasolina

            st.markdown("---") # Linha horizontal para separar as seções
            st.subheader("💡 Qual vale mais a pena?")

            if relacao <= 0.70:
            # st.sucess cria um banner verde de sucesso
                st.success(f"**ETANOL** é a melhor escolha!(Rendimento: {relacao:.1%})")
            else:
            # st.info cria um banner azul informativo
                st.info(f"**GASOLINA** é a melhor escolha!(Rendimento: {relacao:.1%})")

            # 8. EXIBIÇÃO DA TABELA COMPLETA
            st.write("### 📊 Análise por Bairro")

            opcao = st.selectbox("Selecione o combustível para ver o gráfico:",
                                 ["Etanol","Gasolina"])
            if opcao == "Etanol":
                df_analise = etanol_df
            else:
                df_analise = gasolina_df
            
            try:
                grafico_dados = df_analise.groupby('BAIRRO')['PREÇO DE REVENDA'].mean().sort_values()
                st.bar_chart(grafico_dados)
            except Exception as e:
                st.error(f"Erro ao gerar gráfico: {e}")

            st.write("### Detalhes dos Postos (Araraquara)")
            # .sort_values organiza a tabela do preço menor para o maior
            # .dataframe renderiza a tabela interativa onde o usuário pode ordenar as colunas
            st.dataframe(dados_ara[['FANTASIA', 'PRODUTO', 'PREÇO DE REVENDA', 'BAIRRO']].sort_values(by='PREÇO DE REVENDA'))

        else:
            st.warning("Nenhum dado encontrado para Araraquara neste arquivo.")
    else:
        st.warning("O arquivo foi lido, mas não há dados para Araraquara.")
    
except Exception as e:
    st.error(f"Erro ao processar: {e}")