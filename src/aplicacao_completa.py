import sys
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

import streamlit as st
import pandas as pd
from pydantic import ValidationError

from src.validador import MetaAdsReport


def validar_dados(df: pd.DataFrame):
    resultados = []

    for index, row in df.iterrows():
        try:
            report = MetaAdsReport(**row.to_dict())
            resultados.append({
                "index": index,
                "status": "válido",
                "data": report.model_dump()
            })
        except ValidationError as e:
            resultados.append({
                "index": index,
                "status": "inválido",
                "errors": e.errors(),
                "raw_data": row.to_dict()
            })

    return resultados


def main():
    st.title("📊 Validador MetaAdsReport")
    st.write("Envie um arquivo CSV para visualizar e validar os dados.")

    uploaded_file = st.file_uploader("📂 Envie um CSV", type=["csv"])

    if uploaded_file is None:
        st.info("Aguardando envio de um arquivo CSV.")
        return

    # ─────────────────────────────
    # 1️⃣ Leitura do CSV
    # ─────────────────────────────
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Erro ao ler o CSV: {e}")
        return

    # ─────────────────────────────
    # 2️⃣ PREVIEW DO CSV
    # ─────────────────────────────
    st.subheader("👀 Preview dos dados (CSV)")
    st.dataframe(df.head(20))

    st.divider()

    # Botão explícito de validação
    if not st.button("✅ Validar dados"):
        return

    # ─────────────────────────────
    # 3️⃣ Validação
    # ─────────────────────────────
    resultados = validar_dados(df)

    validos = [r for r in resultados if r["status"] == "válido"]
    invalidos = [r for r in resultados if r["status"] == "inválido"]

    # ─────────────────────────────
    # 4️⃣ RESUMO
    # ─────────────────────────────
    st.subheader("📌 Resumo da validação")
    col1, col2 = st.columns(2)
    col1.metric("Registros válidos", len(validos))
    col2.metric("Registros inválidos", len(invalidos))

    st.divider()

    # ─────────────────────────────
    # 5️⃣ TABELA DE VÁLIDOS
    # ─────────────────────────────
    st.subheader("✅ Registros válidos")
    if validos:
        df_validos = pd.DataFrame([v["data"] for v in validos])
        st.dataframe(df_validos)
    else:
        st.success("Nenhum registro válido encontrado.")

    st.divider()

    # ─────────────────────────────
    # 6️⃣ TABELA DE INVÁLIDOS
    # ─────────────────────────────
    st.subheader("❌ Registros inválidos")
    if invalidos:
        df_invalidos = pd.DataFrame([v["raw_data"] for v in invalidos])
        st.dataframe(df_invalidos)

        with st.expander("🔍 Detalhes dos erros"):
            for r in invalidos:
                st.markdown(f"**Index:** {r['index']}")
                st.json(r["errors"])
    else:
        st.success("Todos os registros são válidos 🎉")


if __name__ == "__main__":
    main()
