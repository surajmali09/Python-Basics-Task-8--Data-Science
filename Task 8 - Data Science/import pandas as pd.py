import pandas as pd


data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'Salary': [50000, 60000, 70000, 80000]
}

df = pd.DataFrame(data)


print(df.head())


df['Bonus'] = df['Salary'] * 0.1


print(df.groupby('Age')['Salary'].mean())


df.dropna(inplace=True)

print(df)
