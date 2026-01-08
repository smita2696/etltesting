import cx_Oracle
con=cx_Oracle.connect('HR/hr@localhost:1521/ORCLPDB')
print(con)
cursor=con.cursor()
cursor.execute('select * from employees')
rows=cursor.fetchall()
print(rows)





