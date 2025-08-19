import streamlit as st
import pandas as pd
import plotly.express as px

# Configurações da página
st.set_page_config(layout="wide")

# Carregar os dados
df_reviews = pd.read_csv("dataset/customer reviews.csv")
df_top100_books = pd.read_csv("dataset/Top-100 Trending Books.csv")

# Obter o preço máximo e mínimo dos livros
price_max = df_top100_books["book price"].max()
price_min = df_top100_books["book price"].min()

# Criar a barra lateral com um slider de preços que filtra o preço dos livros
max_price = st.sidebar.slider("Select price range", price_min, price_max, price_max)
df_books = df_top100_books[df_top100_books["book price"] <= max_price]

# Exibir os dados filtrados
df_books

# Criar a barra lateral com o número de avaliações
col1, col2 = st.columns(2)

with col1:
    # Criar o gráfico - Distribuição dos anos de publicação
    fig = px.bar(df_books["year of publication"].value_counts())
    st.plotly_chart(fig)

with col2:
    # Criar o gráfico - Distribuição dos preços dos livros
    fig2 = px.histogram(df_books["book price"])
    st.plotly_chart(fig2)