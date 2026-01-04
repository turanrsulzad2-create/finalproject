CREATE TABLE IF NOT EXISTS doners (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    meat TEXT NOT NULL,
    price INTEGER DEFAULT 0,
    ketchup INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    doner_id INTEGER,
    FOREIGN KEY (doner_id) REFERENCES doners(id)
);

INSERT INTO doners (name, meat, price, ketchup) VALUES
("et doner", "et", 7, 1),
("toyuq doner", "toyuq", 6, 1),
("iskender", "et", 10, 0);

INSERT INTO customers (name, doner_id) VALUES
("Turan", 1),
("Jake", 2);

SELECT * FROM doners;

SELECT * FROM customers;

UPDATE doners
SET price=8
WHERE name="et doner";

UPDATE customers
SET doner_id=3
WHERE name="Jake";

DELETE FROM doners
WHERE price>9;

DELETE FROM customers
WHERE name = "Turan";

SELECT customers.name, doners.name
FROM customers
JOIN doners ON customers.doner_id = doners.id;

