-- Output 1: Including First Test (treat previous marks as 0)
SELECT test_id, marks
FROM (
    SELECT test_id, marks,
           LAG(marks, 1, 0) OVER (ORDER BY test_id) AS prev_marks
    FROM student_marks
) t
WHERE marks > prev_marks
ORDER BY test_id;

---

-- Output 2: Excluding First Test
SELECT test_id, marks
FROM (
    SELECT test_id, marks,
           LAG(marks) OVER (ORDER BY test_id) AS prev_marks
    FROM student_marks
) t
WHERE marks > prev_marks
ORDER BY test_id;