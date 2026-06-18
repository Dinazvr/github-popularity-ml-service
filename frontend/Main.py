import streamlit as st

st.set_page_config(
    page_title="GitHub Popularity ML Service",
    layout="wide"
)

st.title("GitHub Popularity ML Service")

st.write(
    "Минимальный ML-сервис для оценки популярности GitHub-репозиториев."
)

st.markdown("---")

st.header("О проекте")

st.write(
    "Проект состоит из frontend, backend и базы данных."
)

st.write(
    "Frontend реализован на Streamlit, backend — на FastAPI, "
    "а результаты обучения сохраняются в SQLite."
)

st.markdown("---")

st.header("Логика работы сервиса")

st.write(
    "1. Данные загружаются из CSV-файла с информацией о GitHub-репозиториях."
)

st.write(
    "2. Backend обучает модель RandomForestClassifier."
)

st.write(
    "3. Модель предсказывает, является ли репозиторий популярным."
)

st.write(
    "4. Результаты обучения сохраняются в базу данных SQLite."
)

st.info(
    "Используй меню слева для перехода к данным, обучению модели и истории обучений."
)