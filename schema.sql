CREATE TABLE departments(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE employees(id INTEGER PRIMARY KEY, name TEXT NOT NULL, department_id INTEGER NOT NULL REFERENCES departments);
CREATE TABLE categories(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE priorities(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE statuses(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE tickets(
 id INTEGER PRIMARY KEY, title TEXT NOT NULL CHECK(length(trim(title))>0),
 employee_id INTEGER NOT NULL REFERENCES employees,
 category_id INTEGER NOT NULL REFERENCES categories,
 priority_id INTEGER NOT NULL REFERENCES priorities,
 status_id INTEGER NOT NULL REFERENCES statuses);
CREATE TABLE history(id INTEGER PRIMARY KEY, ticket_id INTEGER NOT NULL REFERENCES tickets,
 status_id INTEGER NOT NULL REFERENCES statuses, changed_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE comments(id INTEGER PRIMARY KEY, ticket_id INTEGER NOT NULL REFERENCES tickets,
 employee_id INTEGER NOT NULL REFERENCES employees, body TEXT NOT NULL);
INSERT INTO departments VALUES(1,'Логистика');
INSERT INTO employees VALUES(1,'Иван Петров',1);
INSERT INTO categories VALUES(1,'Оборудование');
INSERT INTO priorities VALUES(1,'Обычный'),(2,'Высокий');
INSERT INTO statuses VALUES(1,'Новая'),(2,'В работе'),(3,'Закрыта');
