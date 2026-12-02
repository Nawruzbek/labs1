# Makefile для lab1.subd (MySQL)
MYSQL   = mysql
DB_USER = root
DB_NAME = lab1_subd

.PHONY: help init s1 s2 s3 s4 all-sql clean db-shell

help:
	@echo "Цели:"
	@echo "  make init     - создать БД и таблицу + тестовые данные"
	@echo "  make s1       - этап 1: выборка из одной таблицы"
	@echo "  make s2       - этап 2: выборка с добавлением (вычисляемые поля)"
	@echo "  make s3       - этап 3: уникальные строки (DISTINCT)"
	@echo "  make s4       - этап 4: диапазон + сортировка"
	@echo "  make all-sql  - выполнить этапы 1..4 подряд"
	@echo "  make db-shell - войти в mysql-консоль"
	@echo "  make clean    - удалить БД"

init:
	$(MYSQL) -u $(DB_USER) < sql/00_init.sql

s1:
	$(MYSQL) -u $(DB_USER) $(DB_NAME) < sql/01_select.sql

s2:
	$(MYSQL) -u $(DB_USER) $(DB_NAME) < sql/02_select_add.sql

s3:
	$(MYSQL) -u $(DB_USER) $(DB_NAME) < sql/03_distinct.sql

s4:
	$(MYSQL) -u $(DB_USER) $(DB_NAME) < sql/04_range_order.sql

all-sql: s1 s2 s3 s4

db-shell:
	$(MYSQL) -u $(DB_USER) $(DB_NAME)

clean:
	$(MYSQL) -u $(DB_USER) -e "DROP DATABASE IF EXISTS $(DB_NAME);"

all: help
