SELECT product_id, day_indicator, dates
FROM day_indicator
WHERE SUBSTRING(day_indicator, EXTRACT(ISODOW FROM dates)::INT, 1) = '1'
ORDER BY product_id, dates;