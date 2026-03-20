import plotly.express as px
import pandas as pd

# Sample data
df = pd.DataFrame({
  "Date": pd.date_range(start="2023-01-01", periods=100),
  "Sales": pd.Series(range(100)) + pd.Series(range(100)).apply(lambda x: x % 10)
})

fig = px.line(df, x="Date", y="Sales", title="Sales Over Time")
fig.show()
