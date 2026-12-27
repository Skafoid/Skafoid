import pandas as pd
import sqlite3

# Подключение к SQLite (создаст файл, если его нет)
conn = sqlite3.connect('data.db')

# Чтение Excel и запись в SQLite
# sheet_name=None — обрабатываются все листы, имя_таблицы — имя для каждой таблицы
df = pd.read_excel('data.xlsx', sheet_name=None)
df.to_sql('данные', conn, if_exists='replace', index=False)

# Если нужно добавить данные к существующей таблице — используйте 'append'
# df.to_sql('данные', conn, if_exists='append', index=False)

conn.commit()
conn.close()