import pandas as pd
import time

print("Задание 4.1")
df = pd.DataFrame({
    'id': [1, 2, 3, 4, 5],
    'name': ['Ирина', 'Павел', 'София', 'Дмитрий', 'Ксения'],
    'age': [28, 31, 26, 35, 29],
    'salary': [65000, 72000, 58000, 91000, 67000],
    'department': ['Analytics', 'Finance', 'Support', 'Marketing', 'Analytics'],
    'hiredate': ['2018-11-03', '2021-06-14', '2022-09-05', '2017-04-21', '2020-12-08'],
    'is_active': [True, True, False, True, False]
})

df.to_parquet('snappy.parquet', compression='snappy')
df.to_parquet('gzip.parquet', compression='gzip')
df.to_parquet('brotli.parquet', compression='brotli')

print("Задание 4.2")
df.to_csv('df.csv', index=False)
size1 = len(open('df.csv', 'rb').read())
size2 = len(open('snappy.parquet', 'rb').read())
size3 = len(open('gzip.parquet', 'rb').read())
size4 = len(open('brotli.parquet', 'rb').read())

print("csv:", size1)
print("snappy:", size2)
print("gzip:", size3)
print("brotli:", size4)

print("Задание 4.3")

start = time.time()
pd.read_csv('df.csv')
print("Время чтения CSV:", time.time() - start)

start = time.time()
pd.read_parquet('snappy.parquet')
print("Время чтения Parquet:", time.time() - start)

print("Задание 4.4")

df1 = pd.read_parquet('snappy.parquet', columns=['name', 'salary'])
print(df1)

print("Задание 4.5")

df1 = pd.read_parquet('snappy.parquet')

print("исходные")
print(df.dtypes)

print("после чтения")
print(df1.dtypes)