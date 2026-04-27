import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv('Ames Housing Dataset.csv')

print("Columns in your file:", df.columns.tolist())


plt.figure(figsize=(10, 6))
sns.histplot(df['price'], kde=True, bins=30, color='blue')
plt.title('Histogram of Home Sales Price (USD)')
plt.xlabel('Sale Price (USD)')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)
plt.show()

plt.figure(figsize=(10, 6))
sns.histplot(df['area'], kde=True, bins=30, color='green')
plt.title('Histogram of Home Square Footage (sq. ft.)')
plt.xlabel('Area (sq. ft.)')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)
plt.show()

plt.figure(figsize=(10, 6))
sns.histplot(df['price'], kde=True, bins=30, color='blue')
plt.title('Histogram of Home Sales Price (USD)')
plt.xlabel('Sale Price (USD)')
plt.ylabel('Frequency')
plt.savefig('price_histogram.png')

plt.figure(figsize=(10, 6))
sns.histplot(df['area'], kde=True, bins=30, color='green')
plt.title('Histogram of Home Square Footage (sq. ft.)')
plt.xlabel('Area (sq. ft.)')
plt.ylabel('Frequency')
plt.savefig('area_histogram.png')

print("Histograms created and saved as PNG files!")