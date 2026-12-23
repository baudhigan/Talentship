CREATE TABLE Students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
);

INSERT INTO Students VALUES
(1, 'Ajay', 98),
(2, 'Vijay', 89),
(3, 'Ajith', 85),
(4, 'Ranjith', 92),
(5, 'Kamal', 90);


-- Get first 100 records
SELECT * FROM Students
LIMIT 100

-- LIMIT
SELECT * FROM Students
LIMIT 3 

-- OFFSET
SELECT * FROM Students
LIMIT 2 OFFSET 2