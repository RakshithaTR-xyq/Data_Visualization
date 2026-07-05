import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data=pd.read_csv("C:\\Users\\Priya\\Downloads\\2020_04_15.csv")
print(data)
#x=data.head()#display top 5 record from dataset
#y=data.tail()
#print(x)
#print(y)
print(data.describe())
df=data[['Name of State / UT','Date','Total Confirmed cases (Including 76 foreign Nationals) ','Cured/Discharged/Migrated','Death']]
df.columns=['name','Dt','Ca','Cu','Dth']
print(df.head())
print(df.tail())
today=df[df.Dt=='2020-04-15']
print(today.head())
#sort by death
maxdt=today.sort_values(by='Dth')
print(maxdt)

maxdt=today.sort_values(by='Dth',ascending=False)
print(maxdt)
tsd=maxdt[0:5]
print(tsd)
tsd=maxdt[0:10]
print(tsd)


sns.barplot(x='Ca',y='Cu',data=tsd, hue='Ca')
plt.show()

