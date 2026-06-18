import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Train Model",
    layout="wide"
)

st.title("Обучение модели")

st.write(
    "На этой странице можно запустить обучение модели через FastAPI backend."
)

model_name = st.text_input(
    "Название модели",
    value="github_popularity_model"
)

if st.button("Обучить модель"):
    try:
        response = requests.post(
            f"{API_URL}/train",
            params={"model_name": model_name}
        )

        if response.status_code == 200:
            result = response.json()

            st.success("Модель успешно обучена!")

            col1, col2, col3 = st.columns(3)

            col1.metric("Accuracy", result["accuracy"])
            col2.metric("Количество строк", result["rows_count"])
            col3.metric("Название модели", result["model_name"])

            st.write("Путь к сохранённой модели:")
            st.code(result["model_path"])

        else:
            st.error("Ошибка при обучении модели")
            st.write(response.text)

    except Exception as e:
        st.error("Backend не отвечает. Проверь, что FastAPI запущен.")
        st.write(e)