-- ============================================================
-- ЭТАП 2: Выборка с добавлением (вычисляемые поля)
-- Тема из методички: 1.1 "Выборка с добавлением"
-- ============================================================

USE lab1_subd;

-- 2.1. Добавляем вычисляемый столбец: бонус = 10% от суммы покупок
SELECT Familiya, Imya, Summa_pokupok,
       Summa_pokupok * 0.10 AS Bonus
FROM Klient;

-- 2.2. Добавляем конкатенацию строк (ФИО одним столбцом)
SELECT Kod_klienta,
       CONCAT(Familiya, ' ', Imya, ' ', IFNULL(Otchestvo, '')) AS FIO,
       Gorod
FROM Klient;

-- 2.3. Добавляем несколько вычисляемых полей сразу
SELECT Familiya,
       Summa_pokupok,
       Summa_pokupok * 0.20                  AS NDS_20,
       Summa_pokupok + Summa_pokupok * 0.20  AS Summa_s_NDS,
       ROUND(Summa_pokupok / 1000, 2)         AS Summa_v_tysyachah
FROM Klient
ORDER BY Summa_pokupok DESC;
