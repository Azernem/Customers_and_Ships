import sqlite3

def query_clients_with_heavy_orders():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        " SELECT Name \
          FROM Client \
          WHERE id_client IN ( \
        SELECT id_client FROM Table_Order WHERE weight > 200 )")
    
    rows = cursor.fetchall()

    for row in rows:
        print(row[0])

    conn.close()

def req2():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id_client, COUNT(*) "
        " FROM Table_Order "
        "GROUP BY id_client;"
        )
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

def req3():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id_container, type "
        "FROM Container "
        " WHERE id_container NOT IN ( "
         "SELECT id_container FROM Batch_of_container) "
)
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()



def req11():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * from ViewClientsWithOrders"
        )
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

def req12():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        
"SELECT * FROM ViewContainerLoadSummary;"
        )
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

def req13():
    conn = sqlite3.connect("mydatabase.db")
    cursor = conn.cursor()

    cursor.execute(
        
"SELECT * FROM ViewShipSchedules;"

        )
    
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()