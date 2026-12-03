import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA  # Modelo de predições com média móvel

df = pd.read_csv("../data/coffes_sales.csv")
df['data'] = pd.to_datetime(df['data'])
df = df.sort_values("data")

print(df.head())

days = 7
training = df.iloc[:-days]      # Operador : = "Todo mundo"
test = df.iloc[-days:].copy()   # últimos 7 dias
print("Dias do treino: ", len(training))
print("Dias do teste: ", len(test))

model = AutoARIMA(season_length=days)
model.fit(training["sales"])

prediction = model.predict(h=days)
test["prediction"] = prediction["mean"]
print(test.round(1))

fig = px.line(
    test, x="data",
    y=["sales", "prediction"],
    markers=True,
    title="últimos 7 dias: Vendas reais e previsão",
    labels={"data": "Data", "value": "Unidades vendidas", "variable": "Série"}
)
fig.show()

erro = (test["sales"] - test["prediction"]).abs().mean()
print(f"O erro médio foi de {erro:.1f} unidades vendidas por dia.")

model.fit(df["sales"])
future = pd.DataFrame({
    "data": pd.date_range(df["data"].max() + pd.Timedelta(days=1), periods=7),
    "prediction": model.predict(h=7)["mean"],
})

print(future.round(1))

fig_final = px.line(
    df, x="data", y="sales",
    title="Vendas da cafeteria e previsão dos próximos 7 dias",
    labels={"data": "Data", "vendas": "Unidades vendidas"},
)
fig_final.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig_final.add_scatter(
    x=future["data"], y=future["prediction"],
    mode="lines+markers", name="Previsão Auto ARIMA",
    line=dict(color="darkorange"),
)