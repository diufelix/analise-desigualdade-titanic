import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"

df = pd.read_csv(url)

print(df.head())
print(df.columns)

df.groupby("class")["survived"].mean()
df.groupby("sex")["survived"].mean()
df.groupby(["sex", "class"])["survived"].mean()

print(df.groupby("class")["survived"].mean())
print(df.groupby("sex")["survived"].mean())
print(df.groupby(["sex", "class"])["survived"].mean())

import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(data=df, x="class", y="survived")
plt.show()