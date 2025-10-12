CREATE TABLE IF NOT EXISTS Client(
  id_client INTEGER PRIMARY KEY, 
  Name VARCHAR(20),
  name_of_firm VARCHAR(20), 
  fax INTEGER, 
  adress VARCHAR(20) CHECK (adress GLOB '[A-Za-z0-9@._-]*'), 
  phone VARCHAR(20) CHECK (phone NOT LIKE '%[^0-9]%'), 
  email VARCHAR(20) CHECK (email LIKE '%@%'), 
  UNIQUE(adress), 
  UNIQUE(phone), 
  UNIQUE(email)
);





CREATE TABLE Container(
  id_container INTEGER PRIMARY KEY,
  type VARCHAR(10), 
  weight_of_empty INTEGER, 
  weight INTEGER CHECK(weight <= 300), 
  number INTEGER,
  volume INTEGER
);

CREATE TABLE Table_Order(
  id_order INTEGER PRIMARY KEY,
  name_of_cargo VARCHAR(10), 
  weight INTEGER CHECK(weight <= 300), 
  volume INTEGER, 
  price INTEGER,
  id_client INTEGER,
  FOREIGN KEY (id_client) REFERENCES Client(id_client)
);

CREATE TABLE Batch_of_container(
  id_batch INTEGER PRIMARY KEY, 
  id_order INTEGER,
  id_container INTEGER,
  number_of_seal INTEGER,
  weight_of_loaded INTEGER, 
  FOREIGN KEY (id_order) REFERENCES Table_Order(id_order),
  FOREIGN KEY (id_container) REFERENCES Container(id_container),
  UNIQUE(id_order)
);

CREATE TABLE Ship(
  id_ship INTEGER PRIMARY KEY, 
  name VARCHAR(20),
  timetable TIMESTAMP, 
  UNIQUE(name)  
);

CREATE TABLE Batch(
  id_assignment INTEGER PRIMARY KEY, 
  id_ship INTEGER,
  id_batch INTEGER,
  FOREIGN KEY (id_ship) REFERENCES Ship(id_ship), 
  FOREIGN KEY (id_batch) REFERENCES Batch_of_container(id_batch)
);



CREATE TABLE IF NOT EXISTS Order_Status (
    id_status INTEGER PRIMARY KEY,
    status_name VARCHAR(20) UNIQUE NOT NULL
);

-- Добавим несколько статусов
INSERT INTO Order_Status (id_status, status_name) VALUES
(1, 'Новый'),
(2, 'В обработке'),
(3, 'Отгружен'),
(4, 'Завершён');

ALTER TABLE Table_Order ADD COLUMN id_status INTEGER DEFAULT 1;

-- Связь с таблицей статусов
PRAGMA foreign_keys=off;

CREATE TABLE Table_Order_new (
  id_order INTEGER PRIMARY KEY,
  name_of_cargo VARCHAR(10), 
  weight INTEGER CHECK(weight <= 300), 
  volume INTEGER, 
  price INTEGER,
  id_client INTEGER,
  id_status INTEGER DEFAULT 1,
  FOREIGN KEY (id_client) REFERENCES Client(id_client),
  FOREIGN KEY (id_status) REFERENCES Order_Status(id_status)
);

INSERT INTO Table_Order_new (id_order, name_of_cargo, weight, volume, price, id_client, id_status)
SELECT id_order, name_of_cargo, weight, volume, price, id_client, 1 FROM Table_Order;

DROP TABLE Table_Order;

ALTER TABLE Table_Order_new RENAME TO Table_Order;

PRAGMA foreign_keys=on;



CREATE TRIGGER IF NOT EXISTS update_order_status_after_batch_insert
AFTER INSERT ON Batch_of_container
BEGIN
  UPDATE Table_Order
  SET id_status = 2 -- "В обработке"
  WHERE id_order = NEW.id_order;
END;

CREATE TRIGGER IF NOT EXISTS update_order_status_after_ship_assignment
AFTER INSERT ON Batch
BEGIN
  UPDATE Table_Order
  SET id_status = 4 -- "Выполнено"
  WHERE id_order = (
    SELECT id_order FROM Batch_of_container WHERE id_batch = NEW.id_batch
  );
END;