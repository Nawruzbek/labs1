-- 00_init.sql — создание БД, таблицы Klient и тестовых данных
DROP DATABASE IF EXISTS lab1_subd;
CREATE DATABASE lab1_subd CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE lab1_subd;

CREATE TABLE Klient (
    Kod_klienta   INT           NOT NULL PRIMARY KEY,
    Familiya      VARCHAR(50)   NOT NULL,
    Imya          VARCHAR(50)   NOT NULL,
    Otchestvo     VARCHAR(50)   NULL,
    Gorod         VARCHAR(50)   NOT NULL,
    Telefon       VARCHAR(20)   NULL,
    Data_rozhd    DATE          NULL,
    Summa_pokupok DECIMAL(12,2) NOT NULL DEFAULT 0
);

INSERT INTO Klient VALUES
(1, 'Ivanov',   'Ivan',  'Ivanovich',  'Moscow', '+7-900-111-11-11', '1990-05-12', 15000.00),
(2, 'Petrov',   'Petr',  'Petrovich',  'Moscow', '+7-900-222-22-22', '1985-11-03',  8200.50),
(3, 'Sidorov',  'Sidor', NULL,         'Kazan',  '+7-900-333-33-33', '1998-02-20',     0.00),
(4, 'Ivanova',  'Anna',  'Sergeevna',  'Moscow', '+7-900-444-44-44', '1992-07-15', 43000.00),
(5, 'Kuznetsov','Oleg',  'Andreevich', 'SPb',    '+7-900-555-55-55', '1979-09-09',  7500.00),
(6, 'Smirnova', 'Elena', 'Viktorovna', 'Kazan',  '+7-900-666-66-66', '2000-01-01', 12000.00),
(7, 'Petrov',   'Pavel', 'Petrovich',  'SPb',    '+7-900-777-77-77', '1988-03-30',  9800.00),
(8, 'Fedorov',  'Fedor', NULL,         'Moscow', NULL,               '1995-12-25',   500.00);

SELECT 'OK: БД lab1_subd и таблица Klient созданы' AS status;
SELECT COUNT(*) AS klientov FROM Klient;
