import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/cropwise_agriculture_data.csv")

# Top 7 rice producing states
rice = df[df['CROP'] == 'RICE']
top_states = rice.groupby('STATE')['PRODUCTION'].sum().sort_values(ascending=False).head(7)

plt.figure()
top_states.plot(kind='bar')
plt.title("Top 7 Rice Producing States")
plt.ylabel("Production (1000 tons)")
plt.tight_layout()
plt.show()

# Sugarcane 50-year trend
sugar = df[df['CROP'] == 'SUGARCANE']
trend = sugar.groupby('YEAR')['PRODUCTION'].sum()

plt.figure()
plt.plot(trend)
plt.title("India Sugarcane Production (50 Years)")
plt.xlabel("Year")
plt.ylabel("Production")
plt.tight_layout()
plt.show()
