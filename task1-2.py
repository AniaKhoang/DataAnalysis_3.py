import pandas as pd

#1
print("Задание 1")

df = pd.DataFrame({
    'id': [1, 2, 3, 4, 5],
    'name': ['Ирина', 'Павел', 'София', 'Дмитрий', 'Ксения'],
    'age': [28, 31, 26, 35, 29],
    'salary': [65000, 72000, 58000, 91000, 67000],
    'department': ['Analytics', 'Finance', 'Support', 'Marketing', 'Analytics'],
    'hiredate': ['2018-11-03', '2021-06-14', '2022-09-05', '2017-04-21', '2020-12-08'],
    'is_active': [True, True, False, True, False]
})

print(df)

#2
print("Задание 2")

df.to_csv('employees.csv')
df.to_csv('employees_no_index.csv', index=False)

print("Задание 2.2")
df1 = pd.read_csv('employees.csv')
print(df1.dtypes)
df2 = pd.read_csv('employees_no_index.csv')
print(df2.dtypes)

print("Задание 2.3")
size1 = len(open('employees.csv', 'rb').read())
size2 = len(open('employees_no_index.csv', 'rb').read())
print("Обычный", size1)
print("False", size2)

print("Задание 2.4")

df_opt = pd.read_csv(
    'employees_no_index.csv',
    dtype={
        'id': 'int16',
        'name': 'category',
    },
    parse_dates=['hiredate'],
    usecols=['id', 'name', 'hiredate'],
)

print(df_opt)
print(df_opt.dtypes)


