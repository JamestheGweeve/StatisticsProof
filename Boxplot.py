import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load ames
df = pd.read_csv('Ames Housing Dataset.csv')   # Change filename if needed

print("Columns in file:", df.columns.tolist())


plt.figure(figsize=(10, 6))
sns.boxplot(x=df['price'], color='skyblue')   # 'x=' makes it horizontal
plt.title('Box Plot of Home Sales Price (USD)')
plt.xlabel('Sale Price (USD)')
plt.grid(True, axis='x', alpha=0.3)
plt.savefig('price_boxplot_horizontal.png')
plt.show()


plt.figure(figsize=(10, 6))
sns.boxplot(x=df['area'], color='lightgreen')   # 'x=' makes it horizontal
plt.title('Box Plot of Home Square Footage (sq. ft.)')
plt.xlabel('Square Footage (sq. ft.)')
plt.grid(True, axis='x', alpha=0.3)
plt.savefig('area_boxplot_horizontal.png')
plt.show()

