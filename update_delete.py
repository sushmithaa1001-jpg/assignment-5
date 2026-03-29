cursor.execute("UPDATE employees SET salary=90000 WHERE id=1")
cursor.execute("DELETE FROM employees WHERE id=2")
conn.commit()