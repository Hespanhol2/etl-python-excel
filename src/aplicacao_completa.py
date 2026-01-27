import sys
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)


import streamlit as st
import pandas as pd
from pydantic import ValidationError

from src.validador import MetaAdsReport

def validar_dados(df):
    try:
        # Se já for um DataFrame, usa direto; caso contrário, tenta ler o CSV
        if isinstance(df, pd.DataFrame):
            data = df
        else:
            data = pd.read_csv(df)
        
        # Lista para armazenar os resultados da validação
        resultados = []

        # Percorre cada linha do DataFrame
        for index, row in df.iterrows():
            try:
                # Valida a linha usando o modelo MetaAdsReport
                report = MetaAdsReport(**row.to_dict())
                resultados.append({"index": index, "status": "válido", "data": report.dict()})
            except ValidationError as e:
                resultados.append({"index": index, "status": "inválido", "errors": e.errors()})

        return resultados
    except FileNotFoundError:
        raise FileNotFoundError("Arquivo não encontrado.")
    except Exception as e:
        raise


def main():
    st.title("Validador MetaAdsReport")
    st.write("Envie um arquivo CSV ou carregue o `data.csv` padrão se existir.")

    uploaded_file = st.file_uploader("Envie um CSV", type=["csv"])
    default_path = os.path.join(ROOT_DIR, "data.csv")

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
        except Exception as e:
            st.error(f"Erro ao ler o CSV enviado: {e}")
            return
        try:
            resultados = validar_dados(df)
        except Exception as e:
            st.error(f"Erro ao validar os dados: {e}")
            return
    else:
        if os.path.exists(default_path):
            if st.button("Carregar CSV padrão"):
                try:
                    resultados = validar_dados(default_path)
                except FileNotFoundError:
                    st.error("Arquivo padrão não encontrado.")
                    return
                except Exception as e:
                    st.error(f"Erro ao validar o CSV padrão: {e}")
                    return
            else:
                st.info(f"Nenhum arquivo enviado. Use o botão para carregar o CSV padrão: {default_path}")
                return
        else:
            st.warning("Nenhum arquivo enviado e `data.csv` padrão não encontrado.")
            csvs = [f for f in os.listdir(ROOT_DIR) if f.lower().endswith('.csv')]
            if csvs:
                st.write("Arquivos CSV encontrados no diretório do projeto:")
                for f in csvs:
                    st.write(f"- {f}")
            return

    # Mostrar resumo dos resultados
    df_resumo = pd.DataFrame([{"index": r["index"], "status": r["status"]} for r in resultados])
    st.subheader("Resumo")
    st.dataframe(df_resumo)

    st.subheader("Detalhes inválidos")
    invalids = [r for r in resultados if r["status"] == "inválido"]
    if invalids:
        for r in invalids:
            st.write(f"Index: {r['index']}")
            st.json(r.get("errors"))
    else:
        st.success("Todos os registros válidos!")

if __name__ == "__main__":
    main()