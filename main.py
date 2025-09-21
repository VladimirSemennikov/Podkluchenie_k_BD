# dbname: - имя базы данных
# user: - имя пользователя
# password: - пароль пользователя
# host: - хост/адрес сервера
# port: - port (5432)

"""
Класс connection - представляет ряд методов работы
с подключением к базе данных


Методы:
- close(): - закрывает подключение
- cursor(): - возвращает объект cursor для осуществления
запросов к БД.
- commit(): поддерживает транзакции
- rollback(): откатывает транзакцию

Метод cursor() объекта connection возвращает
курсор - объект cursor через который можно отправлять запросы

-execute(query, vars=None) - выполняет одну SQL инструкцию
через второй параметр в код SQL
можно передать набор параметров в виде списка или словаря.
-executemany(query, vars_list): - выполняет параметризованное
SQL инструкцию. Через второй параметр принимает наборы значений.

"""

import psycopg2
conn = psycopg2.connect(dbname="postgres", user="postgres", password="Mectb666", host="127.0.0.1")

cursor = conn.cursor()

conn.autocommit = True
sql = "CREATE DATABASE test_data"
# выполняем запрос
cursor.execute(sql)
print("База данных успешно создана!!!")

cursor.close()
conn.close()

