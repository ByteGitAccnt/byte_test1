import mysql.connector

class Repository:
    def __init__(self):
        self.connt = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "",
            database = "py_db"
        )
        
    def add(self , **kargs):
        sql = """INSERT INTO PRODUCT (NAME , DETAILS) VALUES (%s , %s)"""
        value = (kargs.get("name") , kargs.get("details"))
        
        cursor = self.connt.cursor()
        cursor.execute(sql , value)
        self.connt.commit()
        cursor.close()
            
    def get(self):
        sql = """
        SELECT * FROM PRODUCT
        """
        
        cursor = self.connt.cursor()
        cursor.execute(sql )
        product = cursor.fetchall()
            
        return product
        
        