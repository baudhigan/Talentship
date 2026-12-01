CREATE TABLE Courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT
);

CREATE TABLE Students (
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    course_id INTEGER,
    marks INTEGER,
    FOREIGN KEY (course_id)
        REFERENCES Courses(course_id)
);

INSERT INTO Courses VALUES
(1, 'Python'),
(2, 'SQL'),
(3, 'Java');

INSERT INTO Students VALUES
(101, 'Zach', 1, 85),
(102, 'Steve', 2, 90),
(103, 'Mark', 1, 95),
(104, 'Elon', 3, 83),
(105, 'Bill', 2, 72),
(106, 'Tom', NULL,  99);

-- Using COUNT()

SELECT COUNT(*) AS Total_Students 
FROM Students;


-- Using SUM()

SELECT SUM(marks) AS Total_Marks 
FROM Students;


-- Using AVG()

SELECT AVG(marks) AS Average_Marks
FROM Students;


-- Using MIN() & MAX()

SELECT 
    MIN(marks) AS Lowest_Mark,
    MAX(marks) AS Highest_Mark 
FROM Students;

-- Average Mark for Each ROWS (Using GROUP BY)

SELECT course_id, AVG(marks) AS Average_Mark
FROM Students
GROUP BY course_id;


-- Average above 82 (Using HAVING)

SELECT course_id, AVG(marks) AS Average_Marks
FROM Students
GROUP BY course_id
HAVING AVG(marks) > 82;

-- Using INNER JOIN

SELECT Students.student_id AS ID, Students.name AS Name, Courses.course_name AS Course
FROM Students
INNER JOIN Courses
ON Students.course_id = Courses.course_id;

-- Using LEFT JOIN

SELECT Students.student_id AS ID, Students.name AS Name, Courses.course_name AS Course
FROM Students
LEFT JOIN Courses
ON Students.course_id = Courses.course_id;


