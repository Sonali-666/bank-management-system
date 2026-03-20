import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

# Time points(days)
days = np.array([1,2,3,4,5,6,7]).reshape(-1, 1)

#Ice creame sales
sales = np.array([1200,5000,5300,6000,6500,6200,700])

#Plot the data
plt.plot(days, sales, marker='o')#39;o&#39;)
plt.title('Total sales in 7 days')#39;Ice cream sales over 7 days&#39;)
plt.xlabel('Day')#39;Day&#39;)
plt.ylabel('Total sales in 7 Days')#39;Number of ice cream sold&#39;)
plt.grid(True)

# Fit a linear regression to find the trend
model= LinearRegression()
model.fit(days,sales)
trend = model.predict(days)

#plot the trend line
plt.plot(days, trend, linestyle='--',color='red',label='Trend Line')
plt.legend()
plt.show()

day_8= np.array([[8]])
predicted_sales=model.predict(day_8)
print(f"Predcted sales in Day 8:{predicited_sales[0]:.2f}")
