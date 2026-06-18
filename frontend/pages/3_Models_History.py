import pandas as pd
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Models History",
    layout="wide"
)

st.title("История обучений")

st.write(
    "На этой странице отображаются результаты обучений, сохранённые в SQLite."
)

try:
    response = requests.get(f"{API_URL}/models")

    if response.status_code == 200:
        models = response.json()

        if len(models) > 0:
            df = pd.DataFrame(models)

            st.dataframe(df)

            st.markdown("---")

            st.header("Лучшая модель по accuracy")

            best_model = df.sort_values("accuracy", ascending=False).iloc[0]

            col1, col2, col3 = st.columns(3)

            col1.metric("Accuracy", best_model["accuracy"])
            col2.metric("Количество строк", best_model["rows_count"])
            col3.metric("Название модели", best_model["model_name"])

        else:
            st.info("Пока нет сохранённых результатов обучения.")

    else:
        st.error("Не удалось получить историю обучений.")

except Exception as e:
    st.warning("Backend пока недоступен.")
    st.write(e)