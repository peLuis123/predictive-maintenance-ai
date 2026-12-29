import streamlit as st
import pandas as pd
from models_local import SETS, SENSORS, classification, regression, features

st.set_page_config(page_title="Mantenimiento predictivo", layout="wide")
st.title("Mantenimiento predictivo")
st.caption("Datos simulados · Demostración educativa. No usar para decisiones operativas.")
choice = st.selectbox("Experimento", ["AI4I"] + SETS)
is_failure = choice == "AI4I"
st.write("Clasificación de fallas · 20 % reservado para prueba" if is_failure else
         "NASA C-MAPSS · Predicción de ciclos restantes al último registro de cada motor")
if st.button("Entrenar y evaluar localmente"):
    st.session_state.pop("experiment", None)
    with st.spinner("Entrenamiento en CPU…"):
        result = classification() if is_failure else regression(choice)
        st.session_state.experiment = choice, result
if st.session_state.get("experiment", [None])[0] == choice:
    model, metrics, results = st.session_state.experiment[1]
    for column, (name, value) in zip(st.columns(len(metrics)), metrics.items()):
        column.metric(name, f"{value:.3f}")
    if is_failure:
        with st.form("sample"):
            row = {"Type": st.selectbox("Tipo", list("LMH"))}
            for name, value in zip(SENSORS, [298.1, 308.6, 1551., 42.8, 0.]):
                row[name] = st.number_input(name, min_value=0., value=value)
            if st.form_submit_button("Evaluar lectura"):
                score = model.predict_proba(features(pd.DataFrame([row])))[0, 1]
                st.metric("Puntuación de falla sin calibrar", f"{score:.3f}")
    else:
        st.scatter_chart(results, x="Real", y="Estimación")
    st.subheader("Importancia de variables según el bosque")
    st.bar_chart(pd.Series(model.feature_importances_, index=model.feature_names_in_).nlargest(10))
    st.dataframe(results)
    st.download_button("Descargar evaluación", results.to_csv(index=False), f"{choice}.csv")
