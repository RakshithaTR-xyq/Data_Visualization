import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("C:\\Users\\Priya\\Downloads\\Indian_Traffic_Violations.csv")
print(data)
#print(data.head())
#print(data.tail())
#x=data.head()
#y=data.tail()
#print(x)
#print(y)
print(data.describe())
df=data[['Violation_ID','Violation_Type','Location','Driver_Age','License_Type','Registration_State','Traffic_Light_Status','Speed_Limit']]
df.columns=['id','type','location','age','license_type','registration_state','traffic','slimit']
print(df.head())
print(df.tail())
today=df[df.type=="Overloading"]
print(today.head())
maxprice=today.sort_values(by='slimit')
print(maxprice)
maxprice=today.sort_values(by='age',ascending=False)
print(maxprice)
tsd=maxprice[0:20]
print(tsd)
tsd=maxprice[50:100]
print(tsd)

sns.barplot(x="type", y="slimit", data=df)
plt.show()