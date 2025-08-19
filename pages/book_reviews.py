import streamlit as st
import pandas as pd

# Configurações da página
st.set_page_config(layout="wide")

# Carregar os dados
df_reviews = pd.read_csv("dataset/customer reviews.csv")
df_top100_books = pd.read_csv("dataset/Top-100 Trending Books.csv")

# criar a lista de livros
books = df_top100_books["book title"].unique()
book = st.sidebar.selectbox("Select a book", books)

# Filtrar os dados do livro selecionado
df_book = df_top100_books[df_top100_books["book title"] == book]
df_reviews_f = df_reviews[df_reviews["book name"] == book]

#obter informações individuais do livro
book_title = df_book["book title"].iloc[0]
book_genre = df_book["genre"].iloc[0]
book_price = df_book["book price"].iloc[0]
book_rating = df_book["rating"].iloc[0]
book_year = df_book["year of publication"].iloc[0]

# Exibir informações do livro
st.title(book_title)
st.subheader(book_genre)

# Exibir métricas do livro em três colunas
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Price", f"${book_price}")

with col2:
    st.metric("Rating", f"{book_rating:.2f}")

with col3:
    st.metric("Year", book_year)


st.divider()


for row in df_reviews_f.values:
    message = st.chat_message(f"{row[4]}")
    message.write(f"**{row[2]}**")
    message.write(f"**{row[5]}**")