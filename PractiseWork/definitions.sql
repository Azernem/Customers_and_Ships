CREATE VIEW ViewClientsWithOrders AS
SELECT 
    c.id_client,
    c.Name,
    c.name_of_firm,
    COUNT(o.id_order) AS orders_count
FROM Client c
LEFT JOIN Table_Order o ON c.id_client = o.id_client
GROUP BY c.id_client, c.Name, c.name_of_firm;

-- 2. Представление суммарной загрузки контейнеров
CREATE VIEW ViewContainerLoadSummary AS
SELECT 
    cont.id_container,
    cont.type,
    cont.weight_of_empty,
    SUM(bc.weight_of_loaded) AS total_loaded_weight,
    cont.weight_of_empty + COALESCE(SUM(bc.weight_of_loaded), 0) AS total_weight
FROM Container cont
LEFT JOIN Batch_of_container bc ON cont.id_container = bc.id_container
GROUP BY cont.id_container, cont.type, cont.weight_of_empty;

-- 3. Представление расписания кораблей с количеством партий
CREATE VIEW ViewShipSchedules AS
SELECT 
    s.id_ship,
    s.name AS ship_name,
    s.timetable,
    COUNT(b.id_assignment) AS batches_count
FROM Ship s
LEFT JOIN Batch b ON s.id_ship = b.id_ship
GROUP BY s.id_ship, s.name, s.timetable;




cREATE OR REPLACE FUNCTION get_client_order_count(p_client_id INTEGER)
RETURNS INTEGER AS $$
DECLARE
    order_count INTEGER;
BEGIN
    SELECT COUNT(*) INTO order_count
    FROM Table_Order
    WHERE id_client = p_client_id;
    RETURN order_count;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION get_batch_total_weight(p_batch_id INTEGER)
RETURNS INTEGER AS $$
DECLARE
    total_weight INTEGER;
BEGIN
    SELECT cont.weight_of_empty + bc.weight_of_loaded INTO total_weight
    FROM Batch_of_container bc
    JOIN Container cont ON bc.id_container = cont.id_container
    WHERE bc.id_batch = p_batch_id;
    RETURN total_weight;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION get_ship_batch_count(p_ship_id INTEGER)
RETURNS INTEGER AS $$
DECLARE
    batch_count INTEGER;
BEGIN
    SELECT COUNT(*) INTO batch_count
    FROM Batch
    WHERE id_ship = p_ship_id;
    RETURN batch_count;
END;
$$ LANGUAGE plpgsql;