-- ============================================================
-- ЭТАП 3: Выбор уникальных строк (DISTINCT)
-- Тема из методички: 1.1 "Выбор уникальных строк"
-- ============================================================

USE lab1_subd;

-- 3.1. Все города без повторов
SELECT DISTINCT Gorod
FROM Klient;

-- 3.2. Уникальные фамилии (в таблице есть два Petrov)
SELECT DISTINCT Familiya
FROM Klient;

-- 3.3. Комбинация: сколько уникальных городов и фамилий
SELECT COUNT(DISTINCT Gorod)    AS Unikalnyh_gorodov,
       COUNT(DISTINCT Familiya) AS Unikalnyh_familiy
FROM Klient;

-- 3.4. Группировка с агрегатами (родственно DISTINCT, но богаче)
SELECT Gorod,
       COUNT(*)         AS Klientov,
       SUM(Summa_pokupok) AS Itogo_pokupok,
       AVG(Summa_pokupok) AS Sredniy_chek
FROM Klient
GROUP BY Gorod
ORDER BY Itogo_pokupok DESC;
