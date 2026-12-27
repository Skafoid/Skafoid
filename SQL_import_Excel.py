
import pandas as pd
import sqlite3


def create_sql_base():
    conn = sqlite3.connect('sintes.db')

    # sheet_name=None — читаем все листы, получаем словарь {имя_листа: DataFrame}
    sheets = pd.read_excel('tabmend_clear copy.xlsx', sheet_name=None)

    for sheet_name, df in sheets.items():
        df.to_sql(str(sheet_name), conn, if_exists='replace', index=False)
        print(f'Лист «{sheet_name}»: записано {len(df)} строк')

    conn.commit()
    conn.close()

def read_sql_base():
    conn = sqlite3.connect('sintes.db')

    # Список всех таблиц в базе
    tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table'", conn)
    # print(tables)

    # Чтение таблицы в DataFrame
    df = pd.read_sql('SELECT * FROM Лист1', conn)
    # print(df.head())  # первые 5 строк
    # print(df.shape)  # размер: (строки, столбцы)

    cell = df.at[2, '118']
    print(cell)

    conn.close()


# create_sql_base()
print("Чтение базы")
read_sql_base()