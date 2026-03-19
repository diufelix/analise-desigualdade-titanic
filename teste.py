import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)

df["class"] = df["class"].replace({
    "First": "Primeira",
    "Second": "Segunda",
    "Third": "Terceira"
})

df["sex"] = df["sex"].replace({
    "male": "Masculino",
    "female": "Feminino"
})


sns.set_style("whitegrid")
sns.set_context("talk")

sobrevivencia_por_classe = df.groupby("class")["survived"].mean()
sobrevivencia_por_genero = df.groupby("sex")["survived"].mean()
sobrevivencia_por_genero_classe = df.groupby(["sex", "class"])["survived"].mean()

print(sobrevivencia_por_classe)
print(sobrevivencia_por_genero)
print(sobrevivencia_por_genero_classe)


# Sobrevivência por classe
plt.figure(figsize=(8,5))
sns.barplot(data=df, x="class", y="survived", palette="pastel")
plt.title("Taxa de sobrevivência por classe", fontsize=16, weight='bold')
plt.xlabel("Classe do passageiro", fontsize=12)
plt.ylabel("Taxa de sobrevivência", fontsize=12)
plt.ylim(0,1)
plt.show()

# Sobrevivência por gênero
plt.figure(figsize=(8,5))
sns.barplot(data=df, x="sex", y="survived", palette="pastel")
plt.title("Taxa de sobrevivência por gênero", fontsize=16, weight='bold')
plt.xlabel("Gênero", fontsize=12)
plt.ylabel("Taxa de sobrevivência", fontsize=12)
plt.ylim(0,1)
plt.show()

# Sobrevivência por gênero e classe
plt.figure(figsize=(10,6))
sns.barplot(data=df, x="sex", y="survived", hue="class", palette="Set2")
plt.title("Sobrevivência por gênero e classe", fontsize=16, weight='bold')
plt.xlabel("Gênero", fontsize=12)
plt.ylabel("Taxa de sobrevivência", fontsize=12)
plt.ylim(0,1)
plt.legend(title="Classe")
plt.show()
