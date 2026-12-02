-- ============================================================
-- ЭТАП 1: Выборка из одной таблицы (SELECT)
-- Тема из методички: 1.1 "Выборка из одной таблицы"
-- ============================================================

USE lab1_subd;

-- 1.1. Все столбцы, все строки
SELECT * FROM Klient;

-- 1.2. Выбор конкретных столбцов
SELECT Familiya, Imya, Gorod
FROM Klient;

-- 1.3. Переименование столбцов через AS (алиасы)
SELECT Familiya AS Фамилия,
       Imya     AS Имя,
       Gorod    AS Город
FROM Klient;

-- 1.4. Фильтрация WHERE (только Москва)
SELECT Kod_klienta, Familiya, Imya, Gorod
FROM Klient
WHERE Gorod = 'Moscow';

-- 1.5. Сложное условие: Москва И покупки > 10000
SELECT Familiya, Imya, Gorod, Summa_pokupok
FROM Klient
WHERE Gorod = 'Moscow' AND Summa_pokupok > 10000;
