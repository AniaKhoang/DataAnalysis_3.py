import pandas as pd

print("Задание 5.1")
df = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Ольга', 'Дмитрий', 'София'],
    'salary': [65000, 72000, 58000]
})

df2 = df.groupby('name')['salary'].sum().reset_index()

df.to_hdf('data.h5', key='employees', mode='w')
df2.to_hdf('data.h5', key='salary', mode='a')

print("Задание 5.2")
df1 = pd.read_hdf('data.h5', key='employees')
print(df1)

print("Задание 5.3")
df.to_hdf('fixed.h5', key='employees', format='fixed')
df.to_hdf('table.h5', key='employees', format='table', data_columns=True)

df1 = pd.read_hdf('fixed.h5', key='employees')
df2 = pd.read_hdf('table.h5', key='employees')

print("fixed")
print(df1)

print("table")
print(df2)

df3 = pd.read_hdf('table.h5', key='employees', where='salary > 60000')

print("Зарплата больше 60000")
print(df3)

print("Задание 5.4")
df1 = pd.read_hdf('table.h5', key='employees', where='salary > 60000')
print(df1)

print("Задание 5.5")
df.to_csv('employees.csv', index=False)

size1 = len(open('employees.csv', 'rb').read())
size2 = len(open('fixed.h5', 'rb').read())
size3 = len(open('table.h5', 'rb').read())

print("CSV:", size1)
print("HDF5 fixed:", size2)
print("HDF5 table:", size3)