import plotly.graph_objects as go
# Data
fruits = ["Apple" , "Banana" , "orange" , "Grapes"]
sales = [100, 150, 80, 120]
# Create a bar chart
fig = go.Figure(data=[go.Bar(x=fruits, y= sales)])
# show the chart
fig.show()
