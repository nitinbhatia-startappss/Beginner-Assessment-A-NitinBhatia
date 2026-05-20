-- write your solution here


SELECT 
    s.emp_name AS employee,

    -- Income
    s.base_salary * 100 / 100 AS basic,
    s.base_salary * 4 / 100 AS allowance,
    s.base_salary * 6 / 100 AS others,

    -- Gross Salary
    (
        s.base_salary * 100 / 100 +
        s.base_salary * 4 / 100 +
        s.base_salary * 6 / 100
    ) AS gross,

    -- Deductions
    s.base_salary * 5 / 100 AS insurance,
    s.base_salary * 6 / 100 AS health,
    s.base_salary * 4 / 100 AS house,

    -- Total Deductions
    (
        s.base_salary * 5 / 100 +
        s.base_salary * 6 / 100 +
        s.base_salary * 4 / 100
    ) AS total_deductions,

    -- Net Pay
    (
        (
            s.base_salary * 100 / 100 +
            s.base_salary * 4 / 100 +
            s.base_salary * 6 / 100
        )
        -
        (
            s.base_salary * 5 / 100 +
            s.base_salary * 6 / 100 +
            s.base_salary * 4 / 100
        )
    ) AS net_pay

FROM salary s
ORDER BY s.emp_name;