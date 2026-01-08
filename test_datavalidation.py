
import cx_Oracle

def test_datavalidation(browserinstance):
    cursor=browserinstance
    cursor.execute('select count(*) from employees')
    row=cursor.fetchall()
    assert row[0][0]==107
    print(row)
