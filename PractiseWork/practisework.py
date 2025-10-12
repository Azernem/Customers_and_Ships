import sqlite3
from datetime import datetime, timedelta
import random
import os
from requests import *

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def random_name():
    first_names = ['Иван', 'Сергей', 'Алексей', 'Дмитрий', 'Михаил', 'Николай']
    last_names = ['Петров', 'Куликов', 'Иванов', 'Смирнов', 'Васильев', 'Новиков']
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def random_firm():
    firms = ['Tinkoff', 'Yandex', 'Gazprom', 'Lukoil', 'Sberbank', 'Mail.ru']
    return random.choice(firms)

def random_address(i):
    streets = ['Chapaeva', 'Mirnaya', 'Lenina', 'Sovetskaya', 'Pobedy']
    return f"{random.choice(streets)}_{i}"

def random_phone(i):
    return f"{600000 + i}"

def random_email(name, i):
    domains = ['mail.ru', 'yandex.ru', 'gmail.com', 'rambler.ru']
    username = name.lower().replace(' ', '.') + str(i)
    return f"{username}@{random.choice(domains)}"

def random_type_container():
    return random.choice(['20ft', '40ft', 'Reefer', 'OpenTop'])

def random_weight(max_weight=300):
    return random.randint(1, max_weight)

def random_volume():
    return random.randint(10, 100)

def random_cargo():
    cargos = ['Electronics', 'Furniture', 'Clothes', 'Food', 'Machinery']
    return random.choice(cargos)

def random_price():
    return random.randint(1000, 10000)

def random_seal_number(i):
    return 100000 + i

def random_ship_name(i):
    ships = ['Neptune', 'Poseidon', 'Odyssey', 'Atlantis', 'Hercules']
    return f"{random.choice(ships)}_{i}"

def main():
    if os.path.exists('mydatabase.db'):
        os.remove('mydatabase.db')
    conn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()

    # Читаем и выполняем SQL из schema.sql
    with open('PostgreSQL.1 (4).sql', 'r', encoding='utf-8') as f:
        sql_script = f.read()
    cursor.executescript(sql_script)
    conn.commit()

    # Вставляем 300 клиентов
    for i in range(1, 301):
        name = random_name()
        firm = random_firm()
        fax = random.randint(1000, 9999)
        address = random_address(i)
        phone = random_phone(i)
        email = random_email(name, i)
        cursor.execute("""
            INSERT INTO Client (id_client, Name, name_of_firm, fax, adress, phone, email)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (i, name, firm, fax, address, phone, email))
    conn.commit()

    # Вставляем 300 контейнеров
    for i in range(1, 301):
        ctype = random_type_container()
        weight_empty = random_weight(100)
        weight = random_weight(300)
        number = i
        volume = random_volume()
        cursor.execute("""
            INSERT INTO Container (id_container, type, weight_of_empty, weight, number, volume)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (i, ctype, weight_empty, weight, number, volume))
    conn.commit()

    # Вставляем 300 заказов
    for i in range(1, 301):
        cargo = random_cargo()
        weight = random_weight(300)
        volume = random_volume()
        price = random_price()
        id_client = random.randint(1, 300)
        cursor.execute("""
            INSERT INTO Table_Order (id_order, name_of_cargo, weight, volume, price, id_client)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (i, cargo, weight, volume, price, id_client))
    conn.commit()

    # Вставляем 300 партий контейнеров
    for i in range(1, 301):
        id_order = i
        id_container = i
        number_of_seal = random_seal_number(i)
        weight_of_loaded = random_weight(300)
        cursor.execute("""
            INSERT INTO Batch_of_container (id_batch, id_order, id_container, number_of_seal, weight_of_loaded)
            VALUES (?, ?, ?, ?, ?)
        """, (i, id_order, id_container, number_of_seal, weight_of_loaded))
    conn.commit()

    # Вставляем 300 кораблей
    base_time = datetime.now()
    for i in range(1, 301):
        name = random_ship_name(i)
        timetable = base_time + timedelta(days=i)
        cursor.execute("""
            INSERT INTO Ship (id_ship, name, timetable)
            VALUES (?, ?, ?)
        """, (i, name, timetable.strftime('%Y-%m-%d %H:%M:%S')))
    conn.commit()

    # Вставляем 300 партий (Batch)
    for i in range(1, 301):
        id_ship = random.randint(1, 300)
        id_batch = i
        cursor.execute("""
            INSERT INTO Batch (id_assignment, id_ship, id_batch)
            VALUES (?, ?, ?)
        """, (i, id_ship, id_batch))
    conn.commit()

    print("Данные успешно добавлены!")
    conn.close()

    '''onn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()
# transaction
    try:
        conn.execute('BEGIN')

        # Обновляем статус заказа
        cursor.execute("""
            UPDATE Table_Order SET id_status = 3 WHERE id_order = ?
        """, (order_id,))

        # Добавляем новую партию контейнеров
        cursor.execute("""
            INSERT INTO Batch_of_container (id_batch, id_order, id_container, number_of_seal, weight_of_loaded)
            VALUES (?, ?, ?, ?, ?)
        """, (batch_id, order_id, container_id, seal_number, loaded_weight))

        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Ошибка транзакции:", e)
    finally:
        conn.close()'''

def visualize_data1():
    conn = sqlite3.connect('mydatabase.db')

    # 1. Количество заказов по статусам
    query_status = """
    SELECT os.status_name, COUNT(*) as count
FROM Table_Order t
JOIN Order_Status os ON t.id_status = os.id_status
GROUP BY t.id_status
    """
    df_status = pd.read_sql_query(query_status, conn)

    plt.figure(figsize=(8,5))
    sns.barplot(data=df_status, x='status_name', y='count')
    plt.title('Количество заказов по статусам')
    plt.xlabel('Статус заказа')
    plt.ylabel('Количество заказов')
    plt.tight_layout()
    plt.savefig('plot1.png', dpi=300, bbox_inches='tight')
    plt.close()
    conn.close()
    

def visualize_data2():
    conn = sqlite3.connect('mydatabase.db')
    # 2. Распределение типов контейнеров
    query_container = """
    SELECT type, COUNT(*) as count FROM Container GROUP BY type
    """
    df_container = pd.read_sql_query(query_container, conn)

    plt.figure(figsize=(8,5))
    sns.barplot(data=df_container, x='type', y='count')
    plt.title('Распределение контейнеров по типам')
    plt.xlabel('Тип контейнера')
    plt.ylabel('Количество')
    plt.tight_layout()
    plt.savefig('plot2.png', dpi=300, bbox_inches='tight')
    plt.close()
    conn.close()

def visualize_data3():
    conn = sqlite3.connect('mydatabase.db')

    # 3. Топ-5 клиентов по суммарной стоимости заказов
    query_clients = """
    SELECT c.Name, SUM(t.price) as total_price
    FROM Client c
    JOIN Table_Order t ON c.id_client = t.id_client
    GROUP BY c.id_client
    ORDER BY total_price DESC
    LIMIT 5
    """
    df_clients = pd.read_sql_query(query_clients, conn)

    plt.figure(figsize=(10,6))
    sns.barplot(data=df_clients, x='Name', y='total_price')
    plt.title('Топ-5 клиентов по суммарной стоимости заказов')
    plt.xlabel('Клиент')
    plt.ylabel('Суммарная стоимость заказов')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('plot3.png', dpi=300, bbox_inches='tight')
    plt.close()

    conn.close()

def req10():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM TABLE_ORDER"
        )
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

if __name__ == '__main__':
    main()
    req11()
    visualize_data1()
    visualize_data2()
    visualize_data3()
