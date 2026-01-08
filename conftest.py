from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest
import cx_Oracle

@pytest.fixture(scope='function')
def browserinstance():
    con = cx_Oracle.connect('HR/hr@localhost:1521/ORCLPDB')
    print(con)
    cursor = con.cursor()
    yield cursor


