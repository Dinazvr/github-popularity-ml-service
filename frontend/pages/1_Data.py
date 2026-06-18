from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Data",
    layout="wide"
)

st.title("Данные")

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "github_repositories.csv"

df = pd.read_csv(DATA_PATH)

st.write("На этой странице показан датасет GitHub-репозиториев.")

col1, col2 = st.columns(2)

col1.metric("Количество строк", df.shape[0])
col2.metric("Количество колонок", df.shape[1])

st.markdown("---")

st.header("Первые строки датасета")
st.dataframe(df.head(20))

st.markdown("---")

st.header("Колонки датасета")
st.write(list(df.columns))

st.markdown("---")

if "language" in df.columns:
    st.header("Топ языков программирования")

    language_counts = df["language"].value_counts().head(10)
    st.bar_chart(language_counts)

if "stars" in df.columns:
    st.markdown("---")
    st.header("Статистика по stars")

    st.write(df["stars"].describe())