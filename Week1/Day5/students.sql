CREATE TABLE Students (
    students_id INTEGER,
    names TEXT,
    age INTEGER,
    grade TEXT,
    marks INTEGER
);

INSERT INTO Students VALUES
(101, 'Bala', 25, 'B', 86),
(102, 'Hari', 24, 'A', 99),
(103, 'Joseph', 19, 'A', 92),
(104, 'Arun', 20, 'B', 85),
(105, 'Jade', 18, 'C', 75);


-- Filter by Grade

SELECT * 
FROM Students
WHERE grade = 'A' OR grade = 'B';

-- Sort by Name

SELECT * 
FROM Students
ORDER BY names ASC;

-- Find Students in a Range

SELECT * 
FROM Students
WHERE marks BETWEEN 80 AND 90;
