import pandas as pd

# é preciso instalar o setuptools para o ydata-profiling funcionar, por conta das versões do python mais recente
from ydata_profiling import ProfileReport


df = pd.read_csv('data.csv')
profile = ProfileReport(df, title="Data Profiling Report", explorative=True)
profile.to_file("output.html")

