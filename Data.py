#For section 2.

import pandas as pd

df = pd.read_csv('Ames Housing Dataset.csv')   

print("Column names:", df.columns.tolist())

print("\n" + "="*60)
print("="*60)

# For Price
price = df['price']

print("\nPRICE (USD)")
print(f"Mean              : {price.mean():,.2f}")
print(f"Median            : {price.median():,.2f}")
print(f"Mode              : {price.mode().tolist()}")
print(f"Standard Deviation: {price.std():,.2f}")
print(f"Minimum           : {price.min():,.2f}")
print(f"Maximum           : {price.max():,.2f}")
print(f"Count             : {len(price)}")

# For Area (Square Footage)
area = df['area']

print("\nAREA (sq. ft.)")
print(f"Mean              : {area.mean():,.2f}")
print(f"Median            : {area.median():,.2f}")
print(f"Mode              : {area.mode().tolist()}")
print(f"Standard Deviation: {area.std():,.2f}")
print(f"Minimum           : {area.min():,.2f}")
print(f"Maximum           : {area.max():,.2f}")
print(f"Count             : {len(area)}")

print("\n" + "="*60)
print("="*60)

print("\n| Variable          | Mean            | Median       | St. Dev.       | Minimum      | Maximum       |")
print("|-------------------|-----------------|--------------|----------------|--------------|---------------|")
print(f"| price (USD)      | {price.mean():,.2f} | {price.median():,.0f} | {price.std():,.2f} | {price.min():,.0f} | {price.max():,.0f} |")
print(f"| area (sq. ft.)   | {area.mean():,.2f} | {area.median():,.0f} | {area.std():,.2f} | {area.min():,.0f} | {area.max():,.0f} |")