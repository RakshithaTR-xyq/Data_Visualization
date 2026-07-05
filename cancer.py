import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("C:\\Users\\Priya\\Downloads\\Breast_Cancer.csv")
print(data)
#print(data.head())
#print(data.tail())
#x=data.head()
#y=data.tail()
#print(x)
#print(y)
print(data.describe())
df=data[['Age','T Stage ','6th Stage','Tumor Size','Estrogen Status','Progesterone Status','Survival Months','Status']]
df.columns=['age','t','6th','tsize','estro','proge','survival','status']
print(df.head())
print(df.tail())
today=df[df.status=="Alive"]
print(today.head())
maxprice=today.sort_values(by='age')
print(maxprice)
maxprice=today.sort_values(by='age',ascending=False)
print(maxprice)
tsd=maxprice[0:20]
print(tsd)
tsd=maxprice[50:100]
print(tsd)

sns.barplot(x="status", y="survival", data=df,hue='t')
plt.show()