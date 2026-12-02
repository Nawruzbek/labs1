-- ============================================================
-- ЭТАП 4: Извлечение диапазона строк + сортировка
-- Тема из методички: 1.1 "Извлечение диапазона строк. Сортировка"
-- Примечание: в MySQL вместо TOP n используется LIMIT n
-- ============================================================

USE lab1_subd;

-- 4.1. Сортировка по убыванию суммы покупок
SELECT Familiya, Imya, Summa_pokupok
FROM Klient
ORDER BY Summa_pokupok DESC;

-- 4.2. Сортировка по двум полям: сначала город (A→Z), потом сумма (убыв.)
SELECT Familiya, Imya, Gorod, Summa_pokupok
FROM Klient
ORDER BY Gorod ASC, Summa_pokupok DESC;

-- 4.3. TOP-3 клиента по сумме покупок (аналог TOP 3 в T-SQL)
SELECT Familiya, Imya, Summa_pokupok
FROM Klient
ORDER BY Summa_pokupok DESC
LIMIT 3;

-- 4.4. Диапазон: строки 3–5 после сортировки (LIMIT offset, count)
SELECT Familiya, Imya, Summa_pokupok
FROM Klient
ORDER BY Summa_pokupok DESC
LIMIT 2, 3;

-- 4.5. Сортировка по вычисляемому полю (по возрасту: чем старше — тем выше)
SELECT Familiya, Imya, Data_rozhd,
       TIMESTAMPDIFF(YEAR, Data_rozhd, CURDATE()) AS Vozrast
FROM Klient
WHERE Data_rozhd IS NOT NULL
ORDER BY Vozrast DESC;
