import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("C:\\Users\\Priya\\Downloads\\India_lpg_dataset.csv")

df = data[['Year','Production_MMT','Consumption_MMT','Price_INR',
           'Inflation_Rate','Subsidy_Crore','Import_Dependency_%']]

df.columns = ['Year','P','Consumption','Price','I','Subsidy','Import']

sns.barplot(x='Year', y='Consumption', data=df,hue='Price')
plt.show()