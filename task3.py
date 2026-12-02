import pandas as pd

print("Задание 3.1")

df = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Ольга', 'Дмитрий', 'София'],
    'age': [24, 27, 25],
    'skills': [
        ['Python', 'Pandas', 'SQL'],
        ['Go', 'Docker'],
        ['JavaScript', 'React', 'CSS']
    ]
})

print(df)

print("Задание 3.2")

df.to_json('records.json', orient='records')
df.to_json('columns.json', orient='columns')
df.to_json('index.json', orient='index')
df.to_json('split.json', orient='split')

print("Задание 3.3")

size1 = len(open('records.json', 'rb').read())
size2 = len(open('columns.json', 'rb').read())
size3 = len(open('index.json', 'rb').read())
size4 = len(open('split.json', 'rb').read())

print("records", size1)
print("columns", size2)
print("index", size3)
print("split", size4)

print("Задание 3.4")

df = pd.read_json('records.json', orient='records')
print(df)

print("\n")
df1 = pd.json_normalize(df.to_dict('records'))
print(df1)