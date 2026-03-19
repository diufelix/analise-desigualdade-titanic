import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Ler dados
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)

# Mostrar primeiras linhas e colunas
print(df.head())
print(df.columns)

# Estatísticas
print(df.groupby("class")["survived"].mean())
print(df.groupby("sex")["survived"].mean())
print(df.groupby(["sex", "class"])["survived"].mean())

# Gráficos
sns.barplot(data=df, x="class", y="survived")
plt.show()

sns.barplot(data=df, x="sex", y="survived")
plt.title("Taxa de sobrevivência por gênero")
plt.show()

sns.barplot(data=df, x="sex", y="survived", hue="class")
plt.title("Sobrevivência por gênero e classe")
plt.show()
